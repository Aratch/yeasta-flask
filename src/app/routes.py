import sqlalchemy as sa
from urllib.parse import urlsplit
from flask import flash, redirect, render_template, url_for, request
from flask_login import current_user, login_user, logout_user, login_required  # pyright: ignore[reportMissingTypeStubs, reportUnknownVariableType]

from app import app, db
from app.forms import LoginForm
from app.models import User


@app.route("/")
@app.route("/index")
@login_required  # pyright: ignore[reportUntypedFunctionDecorator]
def index():
    return render_template("index.html", title="Index")


@app.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:  # pyright: ignore[reportAny]
        return redirect(url_for("index"))
    form = LoginForm()
    if form.validate_on_submit():  # pyright: ignore[reportUnknownMemberType]
        user = db.session.scalar(
            sa.select(User).where(User.username == form.username.data)
        )
        if not User or not user.check_password(form.password.data):  # pyright: ignore[reportArgumentType, reportOptionalMemberAccess]
            flash("Invalid username or password")
            return redirect(url_for("login"))
        _ = login_user(user, remember=form.remember_me.data)

        next_page = request.args.get("next")
        if not next_page or urlsplit(next_page).netloc != "":
            next_page = url_for("index")

        return redirect(next_page)
    return render_template("login.html", title="Sign In", form=form)


@app.route("/logout")
def logout():
    _ = logout_user()
    return redirect(url_for("index"))
