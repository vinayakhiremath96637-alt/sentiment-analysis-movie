# 🚀 GitHub Setup Guide

## 📋 Initial Repository Setup

### 1. Create a New Repository on GitHub
1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right → "New repository"
3. Name it: `sentiment-analysis-app`
4. Make it **Public** (for free deployment)
5. Don't initialize with README (we already have one)
6. Click "Create repository"

### 2. Initialize Local Git Repository
```bash
# Initialize git repository
git init

# Add all files
git add .

# Make initial commit
git commit -m "Initial commit: Sentiment Analysis Web App"

# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/sentiment-analysis-app.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## 🔧 GitHub Repository Settings

### 1. Enable GitHub Pages (Optional)
- Go to your repository → Settings → Pages
- Source: Deploy from a branch
- Branch: main
- Folder: / (root)
- Save

### 2. Set up Repository Secrets (for deployment)
Go to Settings → Secrets and variables → Actions

Add these secrets:
- `HEROKU_API_KEY`: Your Heroku API key
- `HEROKU_APP_NAME`: Your Heroku app name
- `HEROKU_EMAIL`: Your Heroku email

## 🚀 Deployment Options

### Option 1: Heroku (Recommended)
1. **Create Heroku Account**
   - Go to [Heroku](https://heroku.com)
   - Sign up for free account

2. **Install Heroku CLI**
   ```bash
   # Windows (using chocolatey)
   choco install heroku-cli
   
   # Or download from: https://devcenter.heroku.com/articles/heroku-cli
   ```

3. **Login to Heroku**
   ```bash
   heroku login
   ```

4. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

5. **Deploy**
   ```bash
   git push heroku main
   ```

6. **Open App**
   ```bash
   heroku open
   ```

### Option 2: Railway
1. Go to [Railway](https://railway.app)
2. Connect your GitHub account
3. Click "New Project" → "Deploy from GitHub repo"
4. Select your repository
5. Railway will automatically deploy your app

### Option 3: Render
1. Go to [Render](https://render.com)
2. Sign up with GitHub
3. Click "New" → "Web Service"
4. Connect your repository
5. Set build command: `pip install -r requirements.txt`
6. Set start command: `gunicorn main:app`
7. Deploy

## 🔄 Continuous Deployment

The GitHub Actions workflow (`.github/workflows/ci.yml`) will:
- ✅ Run tests on every push
- ✅ Deploy to Heroku automatically (if secrets are set)
- ✅ Check app health after deployment

## 📊 Repository Structure
```
sentiment-analysis-app/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions workflow
├── data/                       # Dataset folder
├── models/                     # Trained models
├── static/                     # CSS and JS files
├── templates/                  # HTML templates
├── .gitignore                  # Git ignore rules
├── main.py                     # Flask app
├── train_model.py              # Model training
├── requirements.txt            # Dependencies
├── Procfile                    # Heroku deployment
├── README.md                   # Main documentation
├── QUICKSTART.md              # Quick start guide
└── GITHUB_SETUP.md            # This file
```

## 🧪 Testing Your Setup

### 1. Local Testing
```bash
# Install dependencies
pip install -r requirements.txt

# Download dataset and train model
python train_model.py

# Run app locally
python main.py

# Test the app
python test_app.py
```

### 2. GitHub Actions Testing
- Push your code to GitHub
- Go to Actions tab
- Watch the CI/CD pipeline run
- Check for any errors

### 3. Deployment Testing
- After deployment, visit your app URL
- Test the sentiment analysis functionality
- Check the `/health` endpoint

## 🔧 Troubleshooting

### Common Issues:

1. **"Permission denied" when pushing**
   ```bash
   # Use HTTPS instead of SSH
   git remote set-url origin https://github.com/YOUR_USERNAME/sentiment-analysis-app.git
   ```

2. **GitHub Actions failing**
   - Check the Actions tab for error details
   - Ensure all files are committed
   - Verify Python version compatibility

3. **Heroku deployment failing**
   - Check Heroku logs: `heroku logs --tail`
   - Ensure Procfile is correct
   - Verify all dependencies are in requirements.txt

4. **Model not loading in production**
   - Ensure the dataset is available during build
   - Check that model files are being created
   - Verify file paths are correct

## 📈 Next Steps

1. **Add Features**
   - Fork the repository
   - Create a feature branch
   - Make your changes
   - Submit a pull request

2. **Customize**
   - Modify the UI in `static/style.css`
   - Add new endpoints in `main.py`
   - Improve the model in `train_model.py`

3. **Monitor**
   - Set up logging
   - Add analytics
   - Monitor app performance

## 🎉 Success!

Your sentiment analysis app is now:
- ✅ Version controlled with Git
- ✅ Hosted on GitHub
- ✅ Automatically tested
- ✅ Ready for deployment
- ✅ Open for contributions

---

**Happy Coding! 🚀✨** 