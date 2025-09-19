from flask import Flask, render_template, request, redirect, g, jsonify
from flask_session import Session
import sqlite3

app = Flask(__name__)

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect("books.db")
        g.db.row_factory = sqlite3.Row
    return g.db

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search", methods=["GET"])
def search():
    query = request.args.get("q")
    if query:
        db = get_db()
        books = db.execute("SELECT * FROM books WHERE title LIKE ?", ("%" + query + "%",)).fetchall()
        books = [dict(row) for row in books]
    else:
        books = []
    return jsonify(books)