from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import markdown
import os

# Create Flask app
app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'blog-secret-key-2024')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///blog.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db = SQLAlchemy(app)

# Blog Post Model
class BlogPost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    markdown_content = db.Column(db.Text, nullable=False)
    author = db.Column(db.String(100), nullable=False, default='Anonymous')
    date_posted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    tags = db.Column(db.String(200), default='')

# Routes
@app.route('/')
def home():
    try:
        posts = BlogPost.query.order_by(BlogPost.date_posted.desc()).all()
        return render_template('home.html', posts={'items': posts})
    except Exception as e:
        # If templates don't work, return simple HTML
        return f'''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Modern Blog</title>
            <script src="https://cdn.tailwindcss.com"></script>
        </head>
        <body class="bg-gray-50">
            <div class="max-w-4xl mx-auto py-8 px-4">
                <h1 class="text-4xl font-bold text-center mb-8 text-purple-600">🚀 Modern Blog</h1>
                <div class="bg-white rounded-lg shadow-lg p-8 text-center">
                    <h2 class="text-2xl font-semibold mb-4">Welcome to Your Blog!</h2>
                    <p class="text-gray-600 mb-6">Your blog is now live and ready to use!</p>
                    <a href="/new_post" class="bg-purple-600 text-white px-6 py-3 rounded-lg hover:bg-purple-700 transition-colors">
                        Create Your First Post
                    </a>
                </div>
                <div class="mt-8 text-center">
                    <p class="text-sm text-gray-500">Blog successfully deployed on Render! 🎉</p>
                </div>
            </div>
        </body>
        </html>
        '''

@app.route('/new_post', methods=['GET', 'POST'])
def new_post():
    if request.method == 'POST':
        try:
            title = request.form.get('title', 'Untitled Post')
            content = request.form.get('content', '')
            author = request.form.get('author', 'Anonymous')
            tags = request.form.get('tags', '')
            
            # Convert markdown to HTML
            html_content = markdown.markdown(content, extensions=['codehilite', 'fenced_code'])
            
            # Create new post
            post = BlogPost(
                title=title,
                content=html_content,
                markdown_content=content,
                author=author,
                tags=tags
            )
            
            db.session.add(post)
            db.session.commit()
            
            return redirect(url_for('home'))
        except Exception as e:
            return f"Error creating post: {str(e)}"
    
    # Return simple form if template doesn't work
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>New Post - Modern Blog</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-gray-50">
        <div class="max-w-4xl mx-auto py-8 px-4">
            <h1 class="text-3xl font-bold mb-8 text-purple-600">Create New Post</h1>
            <form method="POST" class="bg-white rounded-lg shadow-lg p-8">
                <div class="mb-6">
                    <label class="block text-sm font-medium text-gray-700 mb-2">Title</label>
                    <input type="text" name="title" required class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500">
                </div>
                <div class="mb-6">
                    <label class="block text-sm font-medium text-gray-700 mb-2">Author</label>
                    <input type="text" name="author" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500">
                </div>
                <div class="mb-6">
                    <label class="block text-sm font-medium text-gray-700 mb-2">Tags</label>
                    <input type="text" name="tags" placeholder="Separate with commas" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500">
                </div>
                <div class="mb-6">
                    <label class="block text-sm font-medium text-gray-700 mb-2">Content (Markdown)</label>
                    <textarea name="content" rows="15" required class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 font-mono" placeholder="# Your Post Title

Write your content here using **Markdown** formatting!

## Features you can use:

- **Bold text** with **double asterisks**
- *Italic text* with *single asterisks*
- `Inline code` with backticks
- [Links](https://example.com)

```python
# Code blocks
def hello():
    print('Hello, World!')
```

Happy writing! 🚀"></textarea>
                </div>
                <div class="flex justify-between">
                    <a href="/" class="px-6 py-3 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50">Cancel</a>
                    <button type="submit" class="px-8 py-3 bg-purple-600 text-white rounded-lg hover:bg-purple-700">Publish Post</button>
                </div>
            </form>
        </div>
    </body>
    </html>
    '''

@app.route('/health')
def health():
    return {'status': 'healthy', 'app': 'Modern Blog', 'version': '1.0'}

# Initialize database
def init_db():
    try:
        with app.app_context():
            db.create_all()
            print("✅ Database initialized successfully")
    except Exception as e:
        print(f"❌ Database initialization error: {e}")

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Get port from environment
    port = int(os.environ.get('PORT', 5000))
    
    # Run app
    print(f"🚀 Starting Modern Blog on port {port}")
    app.run(host='0.0.0.0', port=port, debug=False)
else:
    # For production WSGI servers
    init_db()
