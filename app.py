from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Book, Category, Review
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key'
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

db.init_app(app)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    categories = Category.query.all()
    category_id = request.args.get('category')
    
    if category_id:
        books = Book.query.filter_by(category_id=category_id).all()
    else:
        books = Book.query.all()
    
    return render_template('index.html', books=books, categories=categories, selected_category=category_id)

@app.route('/books/add', methods=['GET', 'POST'])
def add_book():
    categories = Category.query.all()
    
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        year = request.form['year']
        description = request.form.get('description', '')
        category_id = request.form['category_id']
        
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                if not os.path.exists(app.config['UPLOAD_FOLDER']):
                    os.makedirs(app.config['UPLOAD_FOLDER'])
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                image_path = filename
        
        book = Book(
            title=title, 
            author=author, 
            year=year, 
            description=description,
            image=image_path,
            category_id=category_id,
            available=True
        )
        db.session.add(book)
        db.session.commit()
        flash('Book added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add_book.html', categories=categories)

@app.route('/books/borrow/<int:id>')
def borrow_book(id):
    book = Book.query.get_or_404(id)
    if book.available:
        book.available = False
        book.borrow_count += 1
        db.session.commit()
        flash('Book borrowed successfully!', 'success')
    else:
        flash('Book is already borrowed!', 'danger')
    return redirect(url_for('index'))

@app.route('/books/return/<int:id>')
def return_book(id):
    book = Book.query.get_or_404(id)
    if not book.available:
        book.available = True
        db.session.commit()
        flash('Book returned successfully!', 'success')
    else:
        flash('Book is already available!', 'danger')
    return redirect(url_for('index'))

@app.route('/books/delete/<int:id>')
def delete_book(id):
    book = Book.query.get_or_404(id)
    if book.image:
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], book.image)
        if os.path.exists(image_path):
            os.remove(image_path)
    db.session.delete(book)
    db.session.commit()
    flash('Book deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/books/available')
def available_books():
    books = Book.query.filter_by(available=True).all()
    categories = Category.query.all()
    return render_template('available_books.html', books=books, categories=categories)

@app.route('/books/popular')
def popular_books():
    books = Book.query.order_by(Book.borrow_count.desc()).limit(20).all()
    categories = Category.query.all()
    return render_template('popular_books.html', books=books, categories=categories)

@app.route('/books/detail/<int:id>', methods=['GET', 'POST'])
def book_detail(id):
    book = Book.query.get_or_404(id)
    categories = Category.query.all()
    
    if request.method == 'POST':
        user_name = request.form['user_name']
        comment = request.form['comment']
        
        review = Review(book_id=id, user_name=user_name, comment=comment)
        db.session.add(review)
        db.session.commit()
        flash('Review added successfully!', 'success')
        return redirect(url_for('book_detail', id=id))
    
    reviews = Review.query.filter_by(book_id=id).order_by(Review.created_at.desc()).all()
    return render_template('book_detail.html', book=book, reviews=reviews, categories=categories)

@app.route('/books/search')
def search_books():
    query = request.args.get('q', '')
    categories = Category.query.all()
    books = Book.query.filter(Book.title.ilike(f'%{query}%') | Book.author.ilike(f'%{query}%')).all()
    return render_template('search_results.html', books=books, query=query, categories=categories)

@app.route('/categories/add', methods=['POST'])
def add_category():
    name = request.form['name']
    if not Category.query.filter_by(name=name).first():
        category = Category(name=name)
        db.session.add(category)
        db.session.commit()
        flash('Category added successfully!', 'success')
    else:
        flash('Category already exists!', 'danger')
    return redirect(url_for('index'))

def init_categories():
    if Category.query.count() == 0:
        default_categories = [
            'Fiction', 'Non-Fiction', 'Science', 'History', 
            'Biography', 'Fantasy', 'Mystery', 'Romance',
            'Thriller', 'Self-Help', 'Technology', 'Art'
        ]
        for cat_name in default_categories:
            category = Category(name=cat_name)
            db.session.add(category)
        db.session.commit()

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        init_categories()
    app.run(debug=True)