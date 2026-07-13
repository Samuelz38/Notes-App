# App Notes

> A tactile digital index card system. Write in Markdown, flip cards to HTML, and persist everything through a lightweight Flask API — with a UI that feels like paper on a desk.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Screenshots](#screenshots)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the App](#running-the-app)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [How It Works](#how-it-works)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**App Notes** (Portuguese for *"index card box"*) is a full-stack note-taking application built around the metaphor of a physical card box on a desk. Every note is a card — slightly rotated, color-tabbed, and cast with paper-like shadows. The backend is a minimal Flask REST API that persists notes to JSON, so your data survives browser closures, server restarts, and even device changes.

The frontend is intentionally dependency-free: vanilla JavaScript, hand-written CSS, and a single HTML template. No React, no build step, no webpack. Just a browser and a Python process.

---

## Features

| Feature | Description |
|---------|-------------|
| **Markdown Editor** | Write notes with full Markdown support — headings, lists, bold, italic, links, code blocks, and blockquotes. |
| **Live Preview** | Click any card to open a reading view. Markdown is rendered to HTML on the fly with syntax highlighting and styled typography. |
| **One-Click HTML Export** | Convert any note to a standalone `.html` file and download it instantly — complete with embedded CSS. |
| **Persistent Storage** | All notes are saved to a JSON file on the server via Flask. Close the browser, restart the server, come back tomorrow — your cards are still there. |
| **Tactile UI** | Cards have random micro-rotations, brass-colored tabs, paper textures, and smooth hover animations. It feels like a real desk. |
| **CRUD Operations** | Create, read, update, and delete notes through a clean REST API consumed by the frontend. |
| **Keyboard Friendly** | Press `Escape` to close any overlay. Tab through fields naturally. |
| **Responsive** | Works on desktop and mobile with adaptive grid layouts and touch-friendly targets. |

---

## Tech Stack

**Frontend**
- Vanilla JavaScript (ES6+)
- Custom CSS with CSS variables and `@keyframes`
- Google Fonts: Fraunces, Source Sans 3, IBM Plex Mono
- No frameworks, no build tools

**Backend**
- Python 3.10+
- Flask
- Flask-CORS (for cross-origin flexibility during development)
- JSON file-based persistence (no database required)

---

## Screenshots

> *Add your own screenshots here by replacing the placeholders below.*

| Board View | Note Editor | HTML Export |
|:----------:|:-----------:|:-----------:|
| ![Board](docs/screenshots/board.png) | ![Editor](docs/screenshots/editor.png) | ![Export](docs/screenshots/export.png) |
| *The main board with rotated cards* | *Markdown editor with live preview* | *Downloaded HTML file opened in browser* |

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- `pip` package manager

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/fichario.git
   cd fichario
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   source venv/bin/activate        # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install flask flask-cors
   ```

### Running the App

```bash
python app.py
```

The server will start on `http://127.0.0.1:5000/` by default. Open your browser and start writing cards.

> **Note:** On first run, the `data/notes.json` file is created automatically. No manual setup required.

---

## Project Structure

```
app-notes/
│
├── app.py                          # Entry point — runs the Flask server
├── create_app.py                   # Application factory — registers all routes
│
├── data/
│   └── notes.json                  # Persistent note storage (auto-created)
│
├── src/
│   ├── model/
│   │   └── entity_note.py          # Note dataclass with ID generation
│   ├── controller/
│   │   ├── note_manager.py         # JSON read/write operations
│   │   └── transform_markdown_to_html.py  # Markdown → HTML converter
│   └── routers/
│       └── routers.py              # Flask route definitions (REST API)
│
├── templates/
│   └── index.html                  # Single-page frontend (Jinja2 template)
│
├── static/
│   └── index.css                   # Complete stylesheet with design tokens
│
└── README.md                       # This file
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serve the main frontend page |
| `GET` | `/notes` | List all notes (sorted by `updated_at` on the client) |
| `POST` | `/notes` | Create a new note |
| `GET` | `/notes/<note_id>` | Retrieve a single note by ID |
| `PUT` | `/notes/<note_id>` | Update an existing note |
| `DELETE` | `/notes/<note_id>` | Delete a note permanently |
| `POST` | `/notes/<note_id>/transform` | Convert note content from Markdown to HTML and persist |
| `GET` | `/notes/<note_id>/export` | Download the note as a standalone `.html` file |

### Example: Create a Note

```bash
curl -X POST http://localhost:5000/notes \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My First Card",
    "content": "# Hello World\n\nThis is **bold** and *italic*.",
    "isHtml": false,
    "tilt": 0.5,
    "tab": "#4d7c74"
  }'
```

### Example: Export HTML

```bash
curl -O -J http://localhost:5000/notes/n_a1b2c3d4/export
# Downloads: My_First_Card.html
```

---

## How It Works

### Persistence Flow

```
Browser (Frontend)  ──fetch()──►  Flask API  ──json.dump()──►  data/notes.json
                                     ▲                              │
                                     └────────json.load()───────────┘
```

When you click **"Save"**, the frontend sends a JSON payload to the Flask backend. The `NoteManager` appends it to a Python list, serializes it to `data/notes.json`, and returns the saved object. On page load, the reverse happens: the file is read, deserialized, and sent back to the browser as JSON.

### Markdown → HTML Pipeline

1. **In the reading view** (frontend): Markdown is converted to HTML client-side using a lightweight regex-based parser. This gives instant preview without a server round-trip.
2. **In the export action** (backend): The same conversion logic runs in Python, wraps the result in a complete HTML document with embedded CSS, and serves it as a downloadable file via `Content-Disposition: attachment`.

### Design Tokens

The UI is built on a constrained palette inspired by vintage stationery:

| Token | Value | Usage |
|-------|-------|-------|
| `--ink` | `#20232b` | Text on light cards |
| `--paper` | `#f6f1e4` | Card backgrounds |
| `--board` | `#232735` | Dark app background |
| `--brass` | `#c79a3a` | Accent buttons and highlights |
| `--teal` | `#4d7c74` | Primary actions and badges |
| `--danger` | `#a8503f` | Delete actions |

---

## Contributing

Contributions are welcome! This is a small, opinionated project, so please keep changes focused and consistent with the existing aesthetic.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-idea`)
3. Commit your changes (`git commit -m 'Add amazing idea'`)
4. Push to the branch (`git push origin feature/amazing-idea`)
5. Open a Pull Request

Please ensure your code follows the existing style and includes docstrings for new functions.

---

## License

[MIT](LICENSE) © 2026 — Built with care and a lot of CSS.

> *"Every note is a card. Every card is a thought."*
