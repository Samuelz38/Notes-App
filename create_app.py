from flask import Flask
from flask_cors import CORS

from src.routers.routers import (
    index_router,
    create_note_router,
    get_note_router,
    update_note_router,
    delete_note_router,
    list_notes_router,
    transform_note_router,
    export_note_router,
)


def create_app():
    app = Flask(
        __name__,
        template_folder='templates',
        static_folder='static',
        static_url_path='/static'
    )
    
    CORS(app, resources={r"/notes/*": {"origins": "*"}})

    index_router(app)
    create_note_router(app)
    get_note_router(app)
    update_note_router(app)
    delete_note_router(app)
    list_notes_router(app)
    transform_note_router(app)
    export_note_router(app)

    return app