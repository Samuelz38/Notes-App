from flask import Flask, request, jsonify, render_template, make_response

from src.controller.note_manager import NoteManager
from src.model.entity_note import Note
from src.controller.transform_markdown_to_html import convert_markdown_string_to_html, generate_full_html_page


def index_router(app: Flask):
    @app.route('/')
    def index():
        return render_template('index.html')


def create_note_router(app: Flask):
    @app.route('/notes', methods=['POST'])
    def create_note():
        note_data = request.get_json()
        note = Note(
            title=note_data.get('title', ''),
            content=note_data.get('content', ''),
            is_html=note_data.get('isHtml', False),
            tilt=note_data.get('tilt', 0.0),
            tab=note_data.get('tab', '#4d7c74')
        )
        note_manager = NoteManager()
        created_note = note_manager.create_note(note)
        return jsonify(created_note.to_dict()), 201


def get_note_router(app: Flask):
    @app.route('/notes/<note_id>', methods=['GET'])
    def get_note(note_id):
        note_manager = NoteManager()
        note = note_manager.get_note_by_id(note_id)
        if note:
            return jsonify(note.to_dict()), 200
        return jsonify({'error': 'Note not found'}), 404


def update_note_router(app: Flask):
    @app.route('/notes/<note_id>', methods=['PUT'])
    def update_note(note_id):
        note_data = request.get_json()
        note_manager = NoteManager()
        updated = note_manager.update_note(note_id, note_data)
        if updated:
            return jsonify(updated.to_dict()), 200
        return jsonify({'error': 'Note not found'}), 404


def delete_note_router(app: Flask):
    @app.route('/notes/<note_id>', methods=['DELETE'])
    def delete_note(note_id):
        note_manager = NoteManager()
        success = note_manager.delete_note(note_id)
        if success:
            return jsonify({'message': 'Note deleted successfully'}), 200
        return jsonify({'error': 'Note not found'}), 404


def list_notes_router(app: Flask):
    @app.route('/notes', methods=['GET'])
    def list_notes():
        note_manager = NoteManager()
        notes = note_manager.list_notes()
        return jsonify([note.to_dict() for note in notes]), 200


def transform_note_router(app: Flask):
    @app.route('/notes/<note_id>/transform', methods=['POST'])
    def transform_note(note_id):
        note_manager = NoteManager()
        note = note_manager.get_note_by_id(note_id)
        if not note:
            return jsonify({'error': 'Note not found'}), 404
        
        if note.is_html:
            return jsonify(note.to_dict()), 200
        
        html_content = convert_markdown_string_to_html(note.content)
        note_manager.update_note(note_id, {
            'content': html_content,
            'is_html': True
        })
        updated = note_manager.get_note_by_id(note_id)
        return jsonify(updated.to_dict()), 200


def export_note_router(app: Flask):
    @app.route('/notes/<note_id>/export', methods=['GET'])
    def export_note(note_id):
        note_manager = NoteManager()
        note = note_manager.get_note_by_id(note_id)
        if not note:
            return jsonify({'error': 'Note not found'}), 404
        
        if not note.is_html:
            html_body = convert_markdown_string_to_html(note.content)
        else:
            html_body = note.content
        
        full_html = generate_full_html_page(note.title or 'Nota', html_body)
        
        response = make_response(full_html)
        response.headers['Content-Type'] = 'text/html; charset=utf-8'
        safe_title = (note.title or 'nota').replace(' ', '_').replace('/', '_')
        response.headers['Content-Disposition'] = f'attachment; filename="{safe_title}.html"'
        return response