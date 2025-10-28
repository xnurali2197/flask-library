# Library Management System

A modern Flask-based library management system with SQLite database and Bootstrap 5 UI.

## Features

### Core Features
- ✅ View all books with filtering by category
- ✅ Add new books with image upload
- ✅ Borrow and return books (toggle availability)
- ✅ Delete books with confirmation
- ✅ View available books only
- ✅ Search books by title or author (with magnifying glass icon)
- ✅ View popular books ranked by borrow count

### Book Management
- 📚 Categories for organizing books
- 🖼️ Book cover image upload (optional, with default placeholder)
- 📝 Book descriptions
- ⭐ Review system for books
- 📊 Borrow count tracking

### UI Features
- 🎨 Modern, responsive Bootstrap 5 design
- 🔍 Search with magnifying glass icon
- 📱 Mobile-friendly interface
- 🎯 Category filtering on homepage
- 💫 Smooth hover animations
- 🖼️ Beautiful gradient placeholders for books without images

## Requirements

- Python 3.8+
- pip

## Setup Instructions

### 1. Clone or Create Project Structure

```bash
git clone <repository-url>
cd library_system
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The SQLite database (`database.db`) will be created automatically with default categories.

Access the app at **http://127.0.0.1:5000**

## Project Structure

```
library_system/
├── app.py                      # Flask application with routes
├── models.py                   # SQLAlchemy models (Book, Category, Review)
├── templates/                  # HTML templates
│   ├── base.html              # Base template with navbar
│   ├── index.html             # Homepage with categories
│   ├── add_book.html          # Add new book form
│   ├── available_books.html   # Available books list
│   ├── popular_books.html     # Popular books by borrow count
│   ├── book_detail.html       # Book details and reviews
│   └── search_results.html    # Search results
├── static/                     # Static assets
│   ├── css/
│   │   └── style.css          # Custom styles
│   └── uploads/               # Uploaded book cover images
├── requirements.txt            # Python dependencies
├── README.md                   # Documentation
└── database.db                 # SQLite database (auto-created)
```

## Routes

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | List all books with category filter |
| GET, POST | `/books/add` | Add a new book |
| GET | `/books/borrow/<id>` | Borrow a book |
| GET | `/books/return/<id>` | Return a book |
| GET | `/books/delete/<id>` | Delete a book |
| GET | `/books/available` | List available books |
| GET | `/books/popular` | List popular books by borrow count |
| GET, POST | `/books/detail/<id>` | View book details and add reviews |
| GET | `/books/search?q=query` | Search books by title or author |

## Default Categories

The system comes with 12 pre-configured categories:
- Fiction
- Non-Fiction
- Science
- History
- Biography
- Fantasy
- Mystery
- Romance
- Thriller
- Self-Help
- Technology
- Art

## Features Details

### Book Images
- Upload book cover images (PNG, JPG, JPEG, GIF, WEBP)
- Maximum file size: 16MB
- Books without images display a beautiful gradient placeholder with book icon

### Popular Books
- Automatically tracks how many times each book is borrowed
- Popular books page shows top 10 most borrowed books
- Visual badge shows borrow count

### Reviews
- Users can leave reviews on book detail pages
- Reviews display user name, comment, and timestamp
- Perfect for book recommendations and feedback

### Search
- Search by book title or author name
- Uses magnifying glass icon (🔍) instead of text
- Case-insensitive search

### Category Filtering
- Click category buttons on homepage to filter books
- "All Categories" button to show all books
- Active category is highlighted

## Troubleshooting

### Database is Locked Error
- Ensure the project is not in a OneDrive/cloud synced folder
- Move to a local directory (e.g., `C:\Users\username\Projects`)
- Delete `database.db` and restart the app

### Image Upload Issues
- Check that the `static/uploads/` directory exists
- Verify file permissions
- Ensure uploaded files are valid image formats

### Missing Dependencies
```bash
pip install --upgrade -r requirements.txt
```

## Technologies Used

- **Backend**: Flask 2.3.2
- **Database**: SQLite with Flask-SQLAlchemy
- **Frontend**: Bootstrap 5.3.0
- **Icons**: Bootstrap Icons 1.10.0
- **Image Handling**: Werkzeug

## Notes

- All text is in English for internationalization
- Uses SQLite (no need for external database server)
- Bootstrap 5 loaded via CDN
- Custom CSS for enhanced styling
- Responsive design works on mobile, tablet, and desktop