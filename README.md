Sentiment Analysis Web App 😎📝

A Machine Learning + Flask web application that predicts the sentiment of a review as Positive 😃 or Negative 😢 based on the text input.

📌 Project Overview

This project demonstrates a complete ML pipeline – from text preprocessing, model training, and evaluation to deploying the model as a Flask web app.

It uses an LSTM model trained on movie reviews but can be extended to other types of reviews as well.

🛠 Tech Stack

Python – Core language for ML and backend

TensorFlow / Keras 🤖 – Model training and prediction

Flask 🌐 – Web framework for deployment

HTML + CSS + JavaScript 🎨 – Frontend interface

⚙️ Features

✅ Text Cleaning – Removes HTML tags, URLs, and non-alphabet characters
✅ LSTM Model – Predicts sentiment of reviews
✅ Real-time Prediction – Enter a review and get instant results
✅ Emoji Feedback – Positive reviews show 😃, Negative reviews show 😢
✅ Responsive UI – Simple, clean, and user-friendly

Install dependencies:

pip install -r requirements.txt

Place your trained LSTM model (.h5) and tokenizer (.pkl) in the project folder.

Run the Flask app:

python app.py


Open your browser and go to:

http://127.0.0.1:5000

🖼 Screenshot
![alt text](<Screenshot (61).png>)

✨ Usage

Type any review in the text box.

Click Predict Sentiment.

See the result along with an emoji:

😃 Positive

😢 Negative