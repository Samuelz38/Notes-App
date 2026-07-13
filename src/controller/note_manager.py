import json
import os
from typing import List, Optional
from datetime import datetime
from src.model.entity_note import Note


class NoteManager:
    def __init__(self, file_path: str = "data/notes.json"):
        self.file_path = file_path
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _load(self) -> List[dict]:
        with open(self.file_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save(self, notes: List[dict]):
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump(notes, f, indent=2, ensure_ascii=False)

    def _normalize_fields(self, data: dict) -> dict:
        """Converte camelCase do frontend para snake_case do modelo"""
        mapping = {
            'isHtml': 'is_html',
            'createdAt': 'created_at',
            'updatedAt': 'updated_at',
        }
        normalized = {}
        for key, value in data.items():
            normalized[mapping.get(key, key)] = value
        return normalized

    def create_note(self, note: Note) -> Note:
        notes = self._load()
        notes.append(note.to_dict())
        self._save(notes)
        return note

    def get_note_by_id(self, note_id: str) -> Optional[Note]:
        notes = self._load()
        for n in notes:
            if n.get("id") == note_id:
                return Note.from_dict(n)
        return None

    def list_notes(self) -> List[Note]:
        notes = self._load()
        return [Note.from_dict(n) for n in notes]

    def update_note(self, note_id: str, data: dict) -> Optional[Note]:
        notes = self._load()
        data = self._normalize_fields(data)
        for i, n in enumerate(notes):
            if n.get("id") == note_id:
                notes[i].update(data)
                notes[i]["updated_at"] = datetime.now().isoformat()
                self._save(notes)
                return Note.from_dict(notes[i])
        return None

    def delete_note(self, note_id: str) -> bool:
        notes = self._load()
        original_len = len(notes)
        notes = [n for n in notes if n.get("id") != note_id]
        if len(notes) < original_len:
            self._save(notes)
            return True
        return False