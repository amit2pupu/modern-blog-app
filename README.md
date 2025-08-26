# Modern Blog App

A beautiful, modern blog application built with Flask that supports Markdown formatting for posts.

## Features

- ✨ **Modern UI**: Clean, responsive design with Tailwind CSS
- 📝 **Markdown Support**: Write posts using Markdown with live preview
- 🎨 **Syntax Highlighting**: Code blocks with syntax highlighting
- 📱 **Responsive Design**: Works perfectly on desktop and mobile
- 🔍 **Live Preview**: See how your markdown will look before publishing
- 🏷️ **Tags System**: Organize posts with tags
- ⚡ **Fast & Lightweight**: Built with Flask for optimal performance
- 🎯 **User-Friendly**: Intuitive interface for creating and managing posts

## Screenshots

The app features:
- A beautiful homepage with post cards
- Modern markdown editor with live preview
- Responsive design that works on all devices
- Clean typography and smooth animations

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to `http://localhost:5000`

## Usage

### Creating a New Post

1. Click "New Post" in the navigation
2. Fill in the title, author (optional), and tags
3. Write your content using Markdown in the editor
4. Use the "Preview" button to see how it will look
5. Click "Publish Post" to save

### Markdown Features Supported

- **Headers**: `# H1`, `## H2`, `### H3`
- **Bold text**: `**bold**`
- **Italic text**: `*italic*`
- **Code**: `` `inline code` ``
- **Code blocks**: 
  ```
  ```python
  def hello():
      print("Hello, World!")
  ```
  ```
- **Links**: `[text](url)`
- **Lists**: `- item` or `1. item`
- **Blockquotes**: `> quote text`

### Managing Posts

- **View**: Click on any post title to read the full content
- **Edit**: Click the edit button on any post to modify it
- **Delete**: Click the delete button (with confirmation)

## Project Structure

```
blog-app/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── templates/         # HTML templates
│   ├── base.html      # Base template with navigation
│   ├── home.html      # Homepage with post list
│   ├── new_post.html  # Create new post form
│   ├── edit_post.html # Edit existing post form
│   └── post.html      # Individual post view
└── static/           # Static files (CSS, JS, images)
    ├── css/
    └── js/
```

## Customization

### Changing Colors
The app uses a purple-to-blue gradient theme. You can customize colors by modifying the Tailwind CSS classes in the templates.

### Adding Features
Some ideas for extending the app:
- User authentication and authorization
- Comments system
- Search functionality
- Categories in addition to tags
- Image upload support
- RSS feed generation
- Social media sharing

### Database
The app uses SQLite by default, which creates a `blog.db` file. For production, you can easily switch to PostgreSQL or MySQL by changing the `SQLALCHEMY_DATABASE_URI` in `app.py`.

## Security Notes

- Change the `SECRET_KEY` in `app.py` before deploying to production
- Consider adding user authentication for a multi-user blog
- Implement proper input validation and sanitization for production use

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLAlchemy with SQLite
- **Frontend**: HTML5, Tailwind CSS, JavaScript
- **Markdown**: Python-Markdown with syntax highlighting
- **Icons**: Heroicons (via Tailwind CSS)

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork this project and submit pull requests for any improvements!
