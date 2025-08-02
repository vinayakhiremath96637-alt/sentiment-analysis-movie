#!/usr/bin/env python3
"""
Setup script for Sentiment Analysis Web App
"""

import os
import sys
import subprocess
import urllib.request
import zipfile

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

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version {sys.version.split()[0]} is compatible")
    return True

def install_dependencies():
    """Install required Python packages"""
    return run_command("pip install -r requirements.txt", "Installing dependencies")

def create_directories():
    """Create necessary directories"""
    directories = ['data', 'models', 'static', 'templates']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        else:
            print(f"✅ Directory already exists: {directory}")

def download_sample_data():
    """Download a small sample dataset for testing"""
    sample_data_url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/movie_data.csv"
    sample_file = "data/sample_movie_data.csv"
    
    if not os.path.exists(sample_file):
        print("🔄 Downloading sample data...")
        try:
            urllib.request.urlretrieve(sample_data_url, sample_file)
            print("✅ Sample data downloaded successfully")
            return True
        except Exception as e:
            print(f"❌ Failed to download sample data: {e}")
            return False
    else:
        print("✅ Sample data already exists")
        return True

def main():
    """Main setup function"""
    print("🚀 Setting up Sentiment Analysis Web App...")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Download sample data
    download_sample_data()
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Download the IMDb dataset from:")
    print("   https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews")
    print("2. Place 'IMDB Dataset.csv' in the 'data/' folder")
    print("3. Train the model: python train_model.py")
    print("4. Run the app: python main.py")
    print("5. Open http://localhost:5000 in your browser")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main() 