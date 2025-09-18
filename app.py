from flask import Flask, request, render_template, jsonify
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import re

# Load trained model and tokenizer
model = load_model(r"E:\New folder\datascience\sentiment_analysis\sentiment_lstm_model.h5")
with open(r"E:\New folder\datascience\sentiment_analysis\tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

max_len = 200  # same as used during training

# Initialize Flask app
app = Flask(__name__)

# Clean text function
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'<.*?>', '', text)
    text = re.sub(r'http\S+|www\S+|https\S+', '', text)
    text = re.sub(r'[^a-z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Prediction route
@app.route('/predict', methods=['POST'])
def predict_sentiment():
    data = request.get_json()
    review = data['review']
    review_clean = clean_text(review)

    # Tokenize & pad
    seq = tokenizer.texts_to_sequences([review_clean])
    padded = pad_sequences(seq, maxlen=max_len, padding='post', truncating='post')

    # Predict
    pred = model.predict(padded)[0][0]
    if pred > 0.5:
        sentiment = "Positive 😃"
    else:
        sentiment = "Negative 😢"

    return jsonify({"review": review, "sentiment": sentiment, "probability": float(pred)})

if __name__ == '__main__':
    app.run(debug=True)
