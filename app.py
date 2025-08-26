from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import markdown
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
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
    
    def __repr__(self):
        return f"BlogPost('{self.title}', '{self.date_posted}')"

# Routes
@app.route('/')
def home():
    try:
        page = request.args.get('page', 1, type=int)
        posts = BlogPost.query.order_by(BlogPost.date_posted.desc()).paginate(
            page=page, per_page=5, error_out=False)
        return render_template('home.html', posts=posts)
    except Exception as e:
        app.logger.error(f"Error in home route: {str(e)}")
        return f"<h1>Blog Loading...</h1><p>Setting up database... Please refresh in a moment.</p><p>Error: {str(e)}</p>"

@app.route('/post/<int:post_id>')
def post(post_id):
    try:
        post = BlogPost.query.get_or_404(post_id)
        return render_template('post.html', post=post)
    except Exception as e:
        app.logger.error(f"Error in post route: {str(e)}")
        return redirect(url_for('home'))

@app.route('/new_post', methods=['GET', 'POST'])
def new_post():
    try:
        if request.method == 'POST':
            title = request.form['title']
            markdown_content = request.form['content']
            author = request.form['author'] or 'Anonymous'
            tags = request.form['tags']
            
            # Convert markdown to HTML
            html_content = markdown.markdown(markdown_content, extensions=['codehilite', 'fenced_code'])
            
            post = BlogPost(
                title=title,
                content=html_content,
                markdown_content=markdown_content,
                author=author,
                tags=tags
            )
            
            db.session.add(post)
            db.session.commit()
            flash('Your post has been created!', 'success')
            return redirect(url_for('home'))
        
        return render_template('new_post.html')
    except Exception as e:
        app.logger.error(f"Error in new_post route: {str(e)}")
        flash(f'Error creating post: {str(e)}', 'error')
        return render_template('new_post.html')

@app.route('/preview', methods=['POST'])
def preview():
    try:
        markdown_content = request.json.get('content', '')
        html_content = markdown.markdown(markdown_content, extensions=['codehilite', 'fenced_code'])
        return jsonify({'html': html_content})
    except Exception as e:
        app.logger.error(f"Error in preview route: {str(e)}")
        return jsonify({'html': f'<p>Preview error: {str(e)}</p>'})

@app.route('/health')
def health():
    return {'status': 'healthy', 'message': 'Modern Blog App is running!'}

# Initialize database
def create_tables():
    try:
        with app.app_context():
            db.create_all()
            app.logger.info("Database tables created successfully")
    except Exception as e:
        app.logger.error(f"Error creating database tables: {str(e)}")

if __name__ == '__main__':
    # Create database tables
    create_tables()
    
    # Get port from environment variable or use 5000 as default
    port = int(os.environ.get('PORT', 5000))
    
    # Run the app
    app.run(host='0.0.0.0', port=port, debug=False)
else:
    # For production deployment (when imported by WSGI server)
    create_tables()
