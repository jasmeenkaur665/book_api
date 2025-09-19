from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String

# ----------------------------------------------------
# 1. App + Database setup
# ----------------------------------------------------
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books_api.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# ----------------------------------------------------
# 2. Model
# ----------------------------------------------------
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(String(120), nullable=False)
    author = db.Column(String(120), nullable=False)
    publisher = db.Column(String(120), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "book_name": self.book_name,
            "author": self.author,
            "publisher": self.publisher
        }

# create database tables
with app.app_context():
    db.create_all()

# ----------------------------------------------------
# 3. Routes
# ----------------------------------------------------
@app.route("/")
def hello():
    return {"message": "Book API is running"}

# Create a new book
@app.route("/books", methods=["POST"])
def create_book():
    data = request.get_json()
    new_book = Book(
        book_name=data["book_name"],
        author=data["author"],
        publisher=data["publisher"]
    )
    db.session.add(new_book)
    db.session.commit()
    return jsonify(new_book.to_dict()), 201

# Read all books
@app.route("/books", methods=["GET"])
def get_books():
    books = Book.query.all()
    return jsonify([b.to_dict() for b in books])

# Read a single book by id
@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = Book.query.get_or_404(book_id)
    return jsonify(book.to_dict())

# Update a book by id
@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    book = Book.query.get_or_404(book_id)
    data = request.get_json()
    book.book_name = data.get("book_name", book.book_name)
    book.author = data.get("author", book.author)
    book.publisher = data.get("publisher", book.publisher)
    db.session.commit()
    return jsonify(book.to_dict())

# Delete a book by id
@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return {"message": f"Book {book_id} deleted"}

# ----------------------------------------------------
# 4. Run the server
# ----------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)