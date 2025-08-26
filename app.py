from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import markdown
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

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
    page = request.args.get('page', 1, type=int)
    posts = BlogPost.query.order_by(BlogPost.date_posted.desc()).paginate(
        page=page, per_page=5, error_out=False)
    return render_template('home.html', posts=posts)

@app.route('/post/<int:post_id>')
def post(post_id):
    post = BlogPost.query.get_or_404(post_id)
    return render_template('post.html', post=post)

@app.route('/new_post', methods=['GET', 'POST'])
def new_post():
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

@app.route('/preview', methods=['POST'])
def preview():
    markdown_content = request.json.get('content', '')
    html_content = markdown.markdown(markdown_content, extensions=['codehilite', 'fenced_code'])
    return jsonify({'html': html_content})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    # Use environment port for deployment, fallback to 5000 for local development
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
