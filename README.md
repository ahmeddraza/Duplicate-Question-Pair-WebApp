<div align="center">

# 🔍 Duplicate Question Pair Detector

### Detect whether two questions are semantically similar using Machine Learning

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![Heroku](https://img.shields.io/badge/Heroku-Deployed-430098?style=for-the-badge&logo=heroku&logoColor=white)](https://duplicate-question-pair-3a85de6eefd0.herokuapp.com/)

<br/>

<a href="https://duplicate-question-pair-3a85de6eefd0.herokuapp.com/">
  <img src="https://img.shields.io/badge/🚀_Try_Live_Demo-7c5cfc?style=for-the-badge&logoColor=white" alt="Live Demo" height="45"/>
</a>

<br/><br/>

> _Ever wondered if two questions mean the same thing?_  
> _This app uses advanced NLP feature engineering and a trained ML model to find out._

<br/>

---

</div>

## 📌 About The Project

This web application takes in **two questions** and predicts whether they are **duplicate** (semantically equivalent) or **not**. It is inspired by the famous [Quora Question Pairs](https://www.kaggle.com/c/quora-question-pairs) challenge on Kaggle.

The model uses a rich set of **22+ handcrafted NLP features** combined with **Bag-of-Words** representations, fed into a trained **Random Forest / classification model** to make predictions.

<br/>

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🧠 **Smart NLP Pipeline** | Preprocessing includes contraction expansion, HTML removal, special character handling, and more |
| 📊 **22+ Engineered Features** | Token-based, length-based, and fuzzy matching features extracted from question pairs |
| 🎯 **ML-Powered Predictions** | Trained classification model with Bag-of-Words vectorization |
| 🎨 **Modern UI** | Sleek dark-themed interface with gradient accents and smooth animations |
| ⚡ **Real-Time Results** | Instant duplicate detection with visual feedback |
| 🌐 **Live Deployment** | Deployed and accessible on Heroku |

<br/>

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology |
|-------|-----------|
| **Frontend** | HTML5, CSS3 (Custom dark theme with Inter font) |
| **Backend** | Flask (Python) |
| **ML/NLP** | scikit-learn, NumPy, FuzzyWuzzy, python-distance, BeautifulSoup |
| **Deployment** | Heroku + Gunicorn |

</div>

<br/>

## 🧬 How It Works

The prediction pipeline extracts a comprehensive feature vector from the input question pair:

### 1. 🔧 Text Preprocessing
- Lowercase normalization
- Contraction expansion (_"can't"_ → _"can not"_)
- Special character replacement (_$, %, €, ₹_ → words)
- Large number simplification (_1,000,000_ → _1m_)
- HTML tag removal
- Punctuation stripping

### 2. 📐 Feature Engineering

```
┌─────────────────────────────────────────────────────────┐
│                   22 Handcrafted Features                │
├──────────────┬──────────────────────────────────────────┤
│  Basic (7)   │ Character length, word count, common     │
│              │ words, total words, share ratio           │
├──────────────┼──────────────────────────────────────────┤
│  Token (8)   │ Common word/stop/token ratios (min/max), │
│              │ first & last word match                   │
├──────────────┼──────────────────────────────────────────┤
│  Length (3)  │ Absolute length diff, average token       │
│              │ length, longest common substring ratio    │
├──────────────┼──────────────────────────────────────────┤
│  Fuzzy (4)   │ QRatio, partial ratio, token sort ratio, │
│              │ token set ratio                           │
└──────────────┴──────────────────────────────────────────┘
```

### 3. 🧮 Bag-of-Words Vectorization
Both questions are transformed using a **pre-fitted CountVectorizer**, and the BoW vectors are concatenated with the 22 features.

### 4. 🤖 Model Prediction
The combined feature vector is passed through the **trained classification model**, which outputs whether the questions are duplicates or not.

<br/>

## 📁 Project Structure

```
Duplicate-Question-Pair-WebApp/
│
├── app.py                 # Flask application & routes
├── helper.py              # NLP preprocessing & feature engineering
├── model.pkl              # Trained ML classification model
├── cv.pkl                 # Fitted CountVectorizer (BoW)
├── stopwords.pkl          # Cached stopwords list
├── quora.ipynb            # Jupyter notebook (EDA & model training)
│
├── templates/
│   └── index.html         # Frontend UI template
│
├── requirements.txt       # Python dependencies
├── Procfile               # Heroku process configuration
├── runtime.txt            # Python version specification
└── README.md
```

<br/>

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/ahmeddraza/Duplicate-Question-Pair-WebApp.git
   cd Duplicate-Question-Pair-WebApp
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate        # Linux/Mac
   venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser** and navigate to `http://127.0.0.1:5000`

<br/>

## 🌍 Deployment (Heroku)

The app is deployed on Heroku using Gunicorn as the WSGI server.

```bash
# Login to Heroku
heroku login

# Create a new Heroku app
heroku create your-app-name

# Deploy
git push heroku main
```

Make sure `Procfile`, `runtime.txt`, and `requirements.txt` are in the root directory.

<br/>

## 📷 Demo

<div align="center">

🔗 **[Try the Live Demo](https://duplicate-question-pair-3a85de6eefd0.herokuapp.com/)**

**Example:**

| Question 1 | Question 2 | Result |
|------------|------------|--------|
| _"How do I read a book faster?"_ | _"What are speed reading techniques?"_ | ⚠️ Duplicate |
| _"What is Python?"_ | _"How to cook pasta?"_ | ✅ Not Duplicate |

</div>

<br/>

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<br/>

## 📄 License

This project is open source and available for learning and educational purposes.

<br/>

---

<div align="center">

**Built with ❤️ by [Ahmed Raza](https://github.com/ahmeddraza)**

⭐ _Star this repo if you found it useful!_ ⭐

</div>
