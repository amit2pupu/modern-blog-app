#!/bin/bash

echo "🚀 Modern Blog Deployment Setup"
echo "================================"

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    echo "✅ Git initialized"
fi

# Add all files
echo "📁 Adding files to Git..."
git add .

# Commit changes
echo "💾 Committing changes..."
git commit -m "Deploy modern blog app - $(date)"

echo ""
echo "🎉 Your blog is ready for deployment!"
echo ""
echo "Next steps:"
echo "1. Create a GitHub repository"
echo "2. Add remote: git remote add origin YOUR_REPO_URL"
echo "3. Push: git push -u origin main"
echo "4. Deploy to your chosen platform (see DEPLOYMENT.md)"
echo ""
echo "🌟 Recommended: Use Render.com for easiest deployment"
echo "   - Sign up at render.com"
echo "   - Connect GitHub"
echo "   - Deploy in 1 click!"
echo ""
echo "Your blog will be live at: yourblog.onrender.com"
