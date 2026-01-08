from __future__ import annotations

from flask import Blueprint, render_template, request

from app.level1.services import get_home_message  # Level 2 reuses Level 1
from app.level2.forms import ContactForm
from app.level2.services import submit_contact

level2_bp = Blueprint(
    "level2",
    __name__,
    url_prefix="/level2",
    template_folder="templates",
)


@level2_bp.route("/contact", methods=["GET", "POST"])
def contact():
    form = ContactForm()

    confirmation: str | None = None
    if request.method == "POST" and form.validate_on_submit():
        confirmation = submit_contact(form.name.data, form.email.data, form.message.data)

    return render_template(
        "contact.html",
        form=form,
        confirmation=confirmation,
        home_message=get_home_message(),
    )
