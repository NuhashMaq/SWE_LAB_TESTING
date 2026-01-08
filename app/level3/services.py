from __future__ import annotations

from app.level3.models import Note, db


def create_note(title: str, body: str) -> Note:
    note = Note(title=title, body=body)
    db.session.add(note)
    db.session.commit()
    return note


def get_note(note_id: int) -> Note | None:
    return db.session.get(Note, note_id)


def list_notes() -> list[Note]:
    return Note.query.order_by(Note.id.asc()).all()


def update_note(note_id: int, title: str, body: str) -> Note | None:
    note = get_note(note_id)
    if note is None:
        return None
    note.title = title
    note.body = body
    db.session.commit()
    return note


def delete_note(note_id: int) -> bool:
    note = get_note(note_id)
    if note is None:
        return False
    db.session.delete(note)
    db.session.commit()
    return True
