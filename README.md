# 🛍️ Product Review Sentiment Analyzer  
A clean and modern **Flask + Tailwind CSS** web application that predicts whether a product review is **Positive**, **Neutral**, or **Negative** using Natural Language Processing (NLP).

---

## 🚀 Features

- Modern UI using **Tailwind CSS**
- Real-time sentiment analysis through a web interface
- Detects **Positive**, **Neutral**, and **Negative** sentiment
- Accurate neutral & ambiguous review detection using **TextBlob polarity**
- Lightweight Flask backend with simple project structure

---

## 🧠 How It Works

The app uses **TextBlob**, an NLP library, to compute a **polarity score** from the input review.

### Polarity Interpretation:
- **> 0.2** → Positive  
- **< -0.2** → Negative  
- **Else** → Neutral (also captures ambiguous reviews)

Example:  
- “Amazing product!” → +0.8 → Positive  
- “It’s okay, nothing special.” → 0.05 → Neutral  
- “Not bad but not great.” → -0.02 → Neutral  

---



