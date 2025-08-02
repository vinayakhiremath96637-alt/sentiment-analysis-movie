#!/usr/bin/env python3
"""
GitHub Setup Script for Sentiment Analysis Web App
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_git_installed():
    """Check if Git is installed"""
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        print("✅ Git is installed")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git is not installed")
        print("📥 Please install Git from: https://git-scm.com/downloads")
        return False

def initialize_git_repository():
    """Initialize Git repository"""
    if not check_git_installed():
        return False
    
    # Check if already a git repository
    if os.path.exists(".git"):
        print("✅ Git repository already exists")
        return True
    
    # Initialize git repository
    if not run_command("git init", "Initializing Git repository"):
        return False
    
    # Add all files
    if not run_command("git add .", "Adding files to Git"):
        return False
    
    # Make initial commit
    if not run_command('git commit -m "Initial commit: Sentiment Analysis Web App"', "Making initial commit"):
        return False
    
    print("✅ Git repository initialized successfully")
    return True

def setup_github_remote():
    """Set up GitHub remote repository"""
    print("\n📋 GitHub Repository Setup")
    print("=" * 50)
    
    # Check if remote already exists
    try:
        result = subprocess.run(["git", "remote", "-v"], capture_output=True, text=True)
        if "origin" in result.stdout:
            print("✅ GitHub remote already configured")
            return True
    except:
        pass
    
    print("🔗 To connect to GitHub, you need to:")
    print("1. Create a new repository on GitHub")
    print("2. Copy the repository URL")
    print("3. Run the following commands:")
    print()
    print("git remote add origin https://github.com/YOUR_USERNAME/sentiment-analysis-app.git")
    print("git branch -M main")
    print("git push -u origin main")
    print()
    
    # Ask user if they want to proceed
    response = input("Do you want to set up the remote now? (y/n): ").lower().strip()
    
    if response == 'y':
        username = input("Enter your GitHub username: ").strip()
        if username:
            remote_url = f"https://github.com/{username}/sentiment-analysis-app.git"
            
            if run_command(f'git remote add origin {remote_url}', "Adding GitHub remote"):
                if run_command("git branch -M main", "Setting main branch"):
                    print(f"✅ Remote configured: {remote_url}")
                    print("📤 You can now push with: git push -u origin main")
                    return True
    
    return False

def create_sample_data():
    """Create sample data for testing"""
    sample_data = """review,sentiment
This movie was absolutely fantastic! The acting was superb and the plot was engaging from start to finish.,positive
I was really disappointed with this film. The story was confusing and the characters were poorly developed.,negative
The cinematography in this movie is breathtaking. Every scene is beautifully shot and the colors are vibrant.,positive
This is one of the worst movies I've ever seen. The dialogue was terrible and the special effects looked fake.,negative
I loved this film! The soundtrack was amazing and the emotional journey was incredibly moving.,positive"""
    
    os.makedirs("data", exist_ok=True)
    
    with open("data/IMDB Dataset.csv", "w", encoding="utf-8") as f:
        f.write(sample_data)
    
    print("✅ Created sample dataset for testing")

def main():
    """Main setup function"""
    print("🚀 Setting up Git and GitHub for Sentiment Analysis Web App")
    print("=" * 60)
    
    # Initialize Git repository
    if not initialize_git_repository():
        print("❌ Failed to initialize Git repository")
        sys.exit(1)
    
    # Create sample data
    create_sample_data()
    
    # Set up GitHub remote
    setup_github_remote()
    
    print("\n" + "=" * 60)
    print("🎉 Git setup completed!")
    print("\n📋 Next steps:")
    print("1. Create a repository on GitHub")
    print("2. Add the remote: git remote add origin YOUR_REPO_URL")
    print("3. Push to GitHub: git push -u origin main")
    print("4. Set up GitHub Actions (see GITHUB_SETUP.md)")
    print("5. Deploy to your preferred platform")
    print("\n📚 For detailed instructions, see GITHUB_SETUP.md")

if __name__ == "__main__":
    main() 