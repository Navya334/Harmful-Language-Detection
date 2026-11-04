# 🛡️ Hate Speech Detection 

A Machine Learning-based web application that analyzes textual content and identifies whether it belongs to one of three categories: **Hate Speech, Offensive Language, or No Hate**.

This project combines Natural Language Processing (NLP), Machine Learning, and web development to provide an easy-to-use platform for detecting inappropriate and harmful text.

## 🌐 Live Project

**Live Application:** [Open Web Application](https://harmful-language-detection.onrender.com)

## 📖 About the Project

The Hate Speech Detection system is designed to analyze user-provided text and automatically identify its language category.

The application uses TF-IDF to transform text into numerical representations and a trained Machine Learning model to classify the input. A Flask backend handles prediction requests, while the frontend provides a simple interface for users to interact with the system.

# Main Components
* Text classification using Machine Learning.
* NLP-based text feature extraction.
* Flask backend for handling prediction requests.
* User-friendly interface developed with HTML, CSS, and JavaScript.
* Online deployment through Render.

## 🗂️ Folder Structure

```text

hate-speech-detection/
│
└── Backend/
    ├── app.py
    ├── hate_model.pkl
    ├── tfidf_vectorizer.pkl
    ├── requirements.txt
    ├── Procfile
    ├── runtime.txt
    ├── .python-version
    │
    └── frontend/
        ├── index.html
        ├── style.css
        └── script.js
```

## ⚙️ Technologies and Tools

| **Category** | **Technologies Used** |
|:---|:---|
| Programming Language | Python 3.10 |
| Backend Framework | Flask, Flask-CORS |
| Machine Learning | Scikit-learn |
| Natural Language Processing | NLTK, TF-IDF |
| Model Serialization | Joblib |
| Frontend Development | HTML, CSS, JavaScript |
| Cloud Deployment | Render |
| Version Control | GitHub |

## 🧠 Model Development

The project follows a supervised Machine Learning approach to categorize text.

**Text Processing:** NLP techniques are used to prepare textual input for classification.
**TF-IDF:** Extracts important textual features and converts them into numerical vectors.
**Model Prediction:** The trained Scikit-learn classification model identifies the appropriate category.
**Model Storage:** Joblib is used to save and retrieve the trained model and vectorizer.

## ✨ Application Features

* Accepts text input from users.
* Identifies potentially hateful and offensive content.
* Classifies text into three predefined categories.
* Displays prediction results instantly.
* Connects the frontend with a Flask backend.

## 🔄 System Architecture

The application follows a simple request-and-response process:

1. The user submits a sentence through the web interface.
2. JavaScript sends the text to the Flask application.
3. The backend transforms the input using the saved TF-IDF vectorizer.
4. The trained classification model processes the extracted features.
5. The predicted category is sent back to the frontend.
6. The result is displayed to the user.
7.Provides access through a deployed web application.

*Processing Flow:*

Text Input → Frontend → Flask Backend → Text Vectorization → ML Classification → Output

## ☁️ Deployment

The application is hosted on Render, making it accessible through a web browser.

The deployment setup includes:
* Flask application configuration.
* Gunicorn for running the production application.
* Required Python packages listed in requirements.txt.
* Runtime and environment configuration.
* GitHub integration for source code deployment.

## 📊 Project Results
Successfully developed a web-based text classification application that predicts whether the submitted content falls under:

* Hate Speech
* Offensive Language
* No Hate

The project demonstrates the practical use of NLP and Machine Learning in identifying harmful language through an interactive web application.

## 🔮 Future Scope

* Improve prediction accuracy through better training data.
* Introduce multilingual text classification.
* Explore deep learning and transformer-based NLP techniques.
* Include prediction probability and confidence scores.
* Improve the overall user experience.

## 📄 License

This project was developed for learning and educational purposes, demonstrating the integration of Machine Learning with web application development.
