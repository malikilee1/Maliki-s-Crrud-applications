"""Flask frontend. Run with: python app.py  (backend must be running on port 8000)"""

import requests
from flask import Flask, abort, flash, redirect, render_template, request, url_for

import api_client

app = Flask(__name__)
app.secret_key = "dev-secret-change-me"


def form_to_dict(form) -> dict:
    """Turn the HTML form into JSON the API expects."""
    rating = form.get("rating", "").strip()
    return {
        "title": form.get("title", "").strip(),
        "author": form.get("author", "").strip(),
        "year": int(form.get("year") or 0),
        "genre": form.get("genre", "").strip() or "General",
        "rating": float(rating) if rating else None,
    }


def api_errors(response) -> str:
    """Turn a 422 validation response into a readable message."""
    try:
        details = response.json().get("detail", [])
        if isinstance(details, list):
            return "; ".join(f"{d['loc'][-1]}: {d['msg']}" for d in details)
        return str(details)
    except ValueError:
        return f"API error ({response.status_code})"


@app.errorhandler(requests.ConnectionError)
def api_down(_):
    message = "Can't reach the API. Is the backend running?"
    return render_template("error.html", message=message), 503


# Read All
@app.route("/")
def index():
    return render_template("index.html", books=api_client.get_books())


# Read One
@app.route("/books/<int:book_id>")
def detail(book_id):
    book = api_client.get_book(book_id)
    if not book:
        abort(404)
    return render_template("detail.html", book=book)


# Create
@app.route("/books/new", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        data = form_to_dict(request.form)
        r = api_client.create_book(data)
        if r.status_code == 201:
            flash(f'Added "{data["title"]}".', "success")
            return redirect(url_for("detail", book_id=r.json()["id"]))
        flash(api_errors(r), "error")
        return render_template("form.html", book=data, mode="create")
    return render_template("form.html", book={}, mode="create")


# Update
@app.route("/books/<int:book_id>/edit", methods=["GET", "POST"])
def edit(book_id):
    book = api_client.get_book(book_id)
    if not book:
        abort(404)
    if request.method == "POST":
        data = form_to_dict(request.form)
        r = api_client.update_book(book_id, data)
        if r.status_code == 200:
            flash("Changes saved.", "success")
            return redirect(url_for("detail", book_id=book_id))
        flash(api_errors(r), "error")
        return render_template("form.html", book={**data, "id": book_id}, mode="edit")
    return render_template("form.html", book=book, mode="edit")


# Delete
@app.route("/books/<int:book_id>/delete", methods=["POST"])
def delete(book_id):
    r = api_client.delete_book(book_id)
    if r.status_code == 204:
        flash("Book deleted.", "success")
    else:
        flash("Couldn't delete that book.", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(port=5000, debug=True)
