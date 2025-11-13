from flask import Flask, render_template, request, jsonify
from modules.vision_model import classify_image
from modules.nlp_model import analyze_sentiment
from modules.speech_to_text import speech_to_text
from modules.text_to_speech import text_to_speech
from modules.chatbot import chat_response
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/classify', methods=['POST'])
def classify():
    file = request.files['file']
    file_path = os.path.join('static/uploads', file.filename)
    file.save(file_path)
    result = classify_image(file_path)
    return jsonify({'prediction': result})

@app.route('/sentiment', methods=['POST'])
def sentiment():
    text = request.form['text']
    result = analyze_sentiment(text)
    return jsonify({'sentiment': result})

@app.route('/speech', methods=['POST'])
def speech():
    file = request.files['audio']
    file_path = os.path.join('static/uploads', file.filename)
    file.save(file_path)
    text = speech_to_text(file_path)
    return jsonify({'text': text})

@app.route('/tts', methods=['POST'])
def tts():
    text = request.form['text']
    audio_file = text_to_speech(text)
    return jsonify({'audio': audio_file})

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.form['message']
    reply = chat_response(user_input)
    return jsonify({'reply': reply})

if __name__ == '__main__':
    app.run(debug=True)
