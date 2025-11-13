// =========================================
// AI-MultiAgent-Demo - Client-Side Script
// =========================================

// Image Classification
document.getElementById('imageForm').onsubmit = async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);
  const res = await fetch('/classify', { method: 'POST', body: formData });
  const data = await res.json();
  document.getElementById('imageResult').innerText = data.prediction;
};

// Sentiment Analysis
document.getElementById('sentimentForm').onsubmit = async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);
  const res = await fetch('/sentiment', { method: 'POST', body: formData });
  const data = await res.json();
  document.getElementById('sentimentResult').innerText = data.sentiment;
};

// Speech-to-Text
document.getElementById('speechForm').onsubmit = async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);
  const res = await fetch('/speech', { method: 'POST', body: formData });
  const data = await res.json();
  document.getElementById('speechResult').innerText = data.text;
};

// Text-to-Speech
document.getElementById('ttsForm').onsubmit = async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);
  const res = await fetch('/tts', { method: 'POST', body: formData });
  const data = await res.json();
  document.getElementById('ttsAudio').src = '/' + data.audio;
};

// Chatbot
document.getElementById('chatForm').onsubmit = async (e) => {
  e.preventDefault();
  const formData = new FormData(e.target);
  const res = await fetch('/chat', { method: 'POST', body: formData });
  const data = await res.json();
  document.getElementById('chatReply').innerText = data.reply;
};
