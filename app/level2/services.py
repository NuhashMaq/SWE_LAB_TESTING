from __future__ import annotations


def submit_contact(name: str, email: str, message: str) -> str:
    # In a real system this might send an email or store in DB.
    return f"Thanks {name}! We received your message." 
