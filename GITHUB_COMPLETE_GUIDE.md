# 🚀 Complete GitHub Setup Guide

## 📋 Prerequisites

### 1. Install Git
Since Git is not installed on your system, you need to install it first:

**Option A: Download from Git Website**
1. Go to: https://git-scm.com/download/win
2. Download the Windows installer
3. Run the installer with default settings
4. Restart your terminal/PowerShell

**Option B: Using Chocolatey (if you have it)**
```powershell
choco install git
```

**Option C: Using Winget (Windows 10/11)**
```powershell
winget install --id Git.Git -e --source winget
```

### 2. Create GitHub Account
1. Go to: https://github.com
2. Sign up for a free account
3. Verify your email address

## 🚀 Step-by-Step Setup

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Download Dataset
1. Go to: https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews
2. Download "IMDB Dataset.csv"
3. Place it in the `data/` folder

### Step 3: Train the Model
```powershell
python train_model.py
```

### Step 4: Test Locally
```powershell
python main.py
```
Then open: http://localhost:5000

### Step 5: Initialize Git (After installing Git)
```powershell
# Initialize git repository
git init

# Add all files
git add .

# Make initial commit
git commit -m "Initial commit: Sentiment Analysis Web App"
```

### Step 6: Create GitHub Repository
1. Go to GitHub.com and sign in
2. Click the "+" icon → "New repository"
3. Name: `sentiment-analysis-app`
4. Make it **Public**
5. Don't initialize with README (we already have one)
6. Click "Create repository"

### Step 7: Connect to GitHub
```powershell
# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/sentiment-analysis-app.git

# Set main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

## 🚀 Deployment Options

### Option 1: Heroku (Recommended)
1. **Create Heroku Account**
   - Go to: https://heroku.com
   - Sign up for free account

2. **Install Heroku CLI**
   ```powershell
   # Using chocolatey
   choco install heroku-cli
   
   # Or download from: https://devcenter.heroku.com/articles/heroku-cli
   ```

3. **Deploy**
   ```powershell
   heroku login
   heroku create your-app-name
   git push heroku main
   heroku open
   ```

### Option 2: Railway (Easiest)
1. Go to: https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway will automatically deploy

### Option 3: Render
1. Go to: https://render.com
2. Sign up with GitHub
3. Click "New" → "Web Service"
4. Connect your repository
5. Build command: `pip install -r requirements.txt`
6. Start command: `gunicorn main:app`
7. Deploy

## 🔧 GitHub Repository Settings

### 1. Enable GitHub Actions
- Go to your repository → Actions tab
- The workflow will run automatically on push

### 2. Set up Secrets (for Heroku deployment)
- Go to Settings → Secrets and variables → Actions
- Add these secrets:
  - `HEROKU_API_KEY`: Your Heroku API key
  - `HEROKU_APP_NAME`: Your Heroku app name
  - `HEROKU_EMAIL`: Your Heroku email

### 3. Enable GitHub Pages (Optional)
- Go to Settings → Pages
- Source: Deploy from a branch
- Branch: main
- Folder: / (root)

## 📊 Project Structure
```
sentiment-analysis-app/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions workflow
├── data/
│   └── IMDB Dataset.csv        # Your dataset (download separately)
├── models/
│   ├── sentiment_model.pkl     # Trained model
│   └── vectorizer.pkl          # Text vectorizer
├── static/
│   ├── style.css               # Beautiful CSS styling
│   └── app.js                  # Frontend JavaScript
├── templates/
│   └── index.html              # Main HTML template
├── .gitignore                  # Git ignore rules
├── main.py                     # Flask web application
├── train_model.py              # Model training script
├── requirements.txt            # Python dependencies
├── Procfile                    # Heroku deployment
├── README.md                   # Main documentation
├── QUICKSTART.md              # Quick start guide
├── GITHUB_SETUP.md            # GitHub setup guide
└── GITHUB_COMPLETE_GUIDE.md   # This file
```

## 🧪 Testing

### Local Testing
```powershell
# Test the app
python test_app.py
```

### GitHub Actions Testing
- Push your code to GitHub
- Go to Actions tab
- Watch the CI/CD pipeline run

### Deployment Testing
- After deployment, visit your app URL
- Test the sentiment analysis functionality
- Check the `/health` endpoint

## 🔧 Troubleshooting

### Git Issues
1. **"git is not recognized"**
   - Install Git from https://git-scm.com/download/win
   - Restart your terminal

2. **"Permission denied"**
   ```powershell
   # Use HTTPS instead of SSH
   git remote set-url origin https://github.com/YOUR_USERNAME/sentiment-analysis-app.git
   ```

### GitHub Issues
1. **"Repository not found"**
   - Check your GitHub username
   - Ensure repository exists
   - Verify you have access

2. **"Authentication failed"**
   - Use GitHub CLI: `gh auth login`
   - Or use personal access token

### Deployment Issues
1. **Heroku deployment failing**
   ```powershell
   heroku logs --tail
   ```

2. **Model not loading**
   - Ensure dataset is in `data/` folder
   - Run `python train_model.py` before deployment

## 📈 Next Steps

1. **Customize the App**
   - Modify UI in `static/style.css`
   - Add features in `main.py`
   - Improve model in `train_model.py`

2. **Add Features**
   - User authentication
   - History tracking
   - Multiple languages
   - API rate limiting

3. **Monitor & Maintain**
   - Set up logging
   - Add analytics
   - Monitor performance
   - Update dependencies

## 🎉 Success Checklist

- ✅ Git installed and configured
- ✅ GitHub repository created
- ✅ Code pushed to GitHub
- ✅ Dependencies installed
- ✅ Model trained
- ✅ App tested locally
- ✅ App deployed to cloud
- ✅ GitHub Actions working
- ✅ App accessible online

## 📚 Additional Resources

- **Git Documentation**: https://git-scm.com/doc
- **GitHub Guides**: https://guides.github.com
- **Flask Documentation**: https://flask.palletsprojects.com
- **Heroku Documentation**: https://devcenter.heroku.com
- **Railway Documentation**: https://docs.railway.app
- **Render Documentation**: https://render.com/docs

---

**Happy Coding! 🚀✨**

Your sentiment analysis app is now ready for the world! 🌍 