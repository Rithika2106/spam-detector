# 🛡️ Spam Detector — Python Project

A simple yet effective **Spam Detector** built using the **Naive Bayes algorithm** from scratch in Python. No external ML libraries needed — just pure Python!

---

## 📁 Project Structure

```
spam_detector/
├── spam_detector.py   # Core Naive Bayes classifier
├── dataset.py         # Training and test data
├── main.py            # Entry point — run this file
└── README.md          # Project documentation
```

---

## 🚀 How to Run

1. Open the `spam_detector/` folder in **VS Code**
2. Make sure Python 3.x is installed
3. Open the terminal and run:

```bash
python main.py
```

---

## 🧠 How It Works

This project uses the **Multinomial Naive Bayes** algorithm:

1. **Training**: The model learns word frequencies in spam vs. ham (not spam) messages.
2. **Prediction**: For a new message, it calculates the probability it belongs to each class using Bayes' theorem.
3. **Laplace Smoothing**: Prevents zero-probability issues for unseen words.

### Formula (simplified):

```
P(spam | message) ∝ P(spam) × ∏ P(word | spam)
P(ham  | message) ∝ P(ham)  × ∏ P(word | ham)
```

The class with the higher score wins.

---

## 📊 Features

- ✅ Trains on labeled spam/ham messages
- ✅ Evaluates accuracy on a test set
- ✅ Interactive mode — type any message to check!
- ✅ No external libraries required (pure Python)
- ✅ Laplace smoothing for better accuracy

---

## 🔧 Customize

- Add more messages to `dataset.py` for better accuracy
- Modify `preprocess()` in `spam_detector.py` to add stop-word removal or stemming
- Integrate `nltk` for advanced text preprocessing

---

## 📌 Requirements

- Python 3.x
- No additional packages needed
