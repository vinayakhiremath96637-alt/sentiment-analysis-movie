# 🎬 Sentiment Analysis Web App

A beautiful and modern web application for analyzing sentiment in movie reviews and text using machine learning. Built with Flask, scikit-learn, and a modern responsive UI.

## ✨ Features

- **Real-time Sentiment Analysis**: Analyze text sentiment instantly
- **Beautiful UI**: Modern, responsive design with smooth animations
- **High Accuracy**: Trained on IMDb movie review dataset (50K reviews)
- **Confidence Scores**: See how confident the model is in its predictions
- **Easy to Use**: Simple text input with instant results

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download this project**
   ```bash
   git clone <your-repo-url>
   cd sentiment-analysis
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Download the dataset**
   - Go to: https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews
   - Download the "IMDB Dataset.csv" file
   - Place it in the `data/` folder

4. **Train the model**
   ```bash
   python train_model.py
   ```

5. **Run the web application**
   ```bash
   python main.py
   ```

6. **Open your browser**
   - Go to: http://localhost:5000
   - Start analyzing sentiment!

## 📁 Project Structure

```
sentiment-analysis/
├── main.py                 # Flask web application
├── train_model.py          # Model training script
├── requirements.txt        # Python dependencies
├── Procfile               # Deployment configuration
├── README.md              # This file
├── data/
│   └── IMDB Dataset.csv   # Dataset (download separately)
├── models/
│   ├── sentiment_model.pkl # Trained model
│   └── vectorizer.pkl     # Text vectorizer
├── static/
│   ├── style.css          # CSS styling
│   └── app.js             # Frontend JavaScript
└── templates/
    └── index.html         # Main HTML template
```

## 🧠 How It Works

### Model Training Process

1. **Data Loading**: Loads 50K IMDb movie reviews
2. **Preprocessing**: Converts sentiments to binary (positive=1, negative=0)
3. **Text Vectorization**: Uses TF-IDF to convert text to numerical features
4. **Model Training**: Trains a Logistic Regression classifier
5. **Model Saving**: Saves the trained model and vectorizer as .pkl files

### Prediction Process

1. **Text Input**: User enters text in the web interface
2. **Vectorization**: Text is converted to TF-IDF features
3. **Prediction**: Model predicts sentiment (positive/negative)
4. **Confidence**: Calculates prediction confidence score
5. **Display**: Shows results with beautiful UI

## 🛠️ Technical Details

### Technologies Used

- **Backend**: Flask (Python web framework)
- **Machine Learning**: scikit-learn (Logistic Regression + TF-IDF)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Deployment**: Gunicorn (WSGI server)

### Model Performance

- **Dataset**: IMDb Movie Reviews (50K samples)
- **Accuracy**: ~85-90% (varies based on training)
- **Features**: TF-IDF with 5000 most common words
- **Algorithm**: Logistic Regression with regularization

## 🚀 Deployment

### Local Development
```bash
python main.py
```

### Production Deployment (Heroku)
1. Create a Heroku account
2. Install Heroku CLI
3. Run these commands:
   ```bash
   heroku create your-app-name
   git add .
   git commit -m "Initial commit"
   git push heroku main
   ```

### Other Platforms
The app can be deployed to any platform that supports Python/Flask:
- Railway
- Render
- DigitalOcean App Platform
- AWS Elastic Beanstalk

## 📊 API Endpoints

### POST /predict
Analyze sentiment of provided text.

**Request:**
```json
{
  "text": "This movie was absolutely fantastic!"
}
```

**Response:**
```json
{
  "sentiment": "Positive",
  "confidence": 0.92,
  "text": "This movie was absolutely fantastic!"
}
```

### GET /health
Check application health and model status.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

## 🔧 Customization

### Adding New Models
1. Modify `train_model.py` to use different algorithms
2. Update the model loading in `main.py`
3. Retrain and test

### UI Customization
- Edit `static/style.css` for styling changes
- Modify `templates/index.html` for layout changes
- Update `static/app.js` for functionality changes

### Dataset Changes
- Replace the IMDb dataset with your own
- Update the preprocessing in `train_model.py`
- Ensure your dataset has 'review' and 'sentiment' columns

## 🐛 Troubleshooting

### Common Issues

1. **"Model not loaded" error**
   - Make sure you've run `python train_model.py`
   - Check that model files exist in `models/` folder

2. **Dataset not found**
   - Download the IMDb dataset from Kaggle
   - Place it in the `data/` folder as "IMDB Dataset.csv"

3. **Import errors**
   - Install all dependencies: `pip install -r requirements.txt`
   - Check Python version (3.7+ required)

4. **Port already in use**
   - Change the port in `main.py` or kill the process using the port

## 📈 Future Enhancements

- [ ] Support for multiple languages
- [ ] More sentiment categories (neutral, mixed)
- [ ] Real-time streaming analysis
- [ ] User authentication and history
- [ ] API rate limiting
- [ ] Model versioning
- [ ] A/B testing framework

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- IMDb for the dataset
- scikit-learn team for the ML library
- Flask team for the web framework
- The open-source community

---

**Happy Sentiment Analyzing! 🎉** 