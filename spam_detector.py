import re
import math
from collections import defaultdict


class SpamDetector:
    """
    A Naive Bayes-based Spam Detector trained on labeled email/SMS data.
    """

    def __init__(self):
        self.spam_word_counts = defaultdict(int)
        self.ham_word_counts = defaultdict(int)
        self.spam_total = 0
        self.ham_total = 0
        self.spam_docs = 0
        self.ham_docs = 0
        self.vocabulary = set()

    def preprocess(self, text):
        """Clean and tokenize the input text."""
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', '', text)
        tokens = text.split()
        return tokens

    def train(self, messages, labels):
        """
        Train the model.

        Args:
            messages (list of str): List of text messages.
            labels (list of str): Corresponding labels — 'spam' or 'ham'.
        """
        for message, label in zip(messages, labels):
            tokens = self.preprocess(message)
            if label == 'spam':
                self.spam_docs += 1
                for token in tokens:
                    self.spam_word_counts[token] += 1
                    self.spam_total += 1
            else:
                self.ham_docs += 1
                for token in tokens:
                    self.ham_word_counts[token] += 1
                    self.ham_total += 1
            self.vocabulary.update(tokens)

        print(f"✅ Training complete!")
        print(f"   Spam messages: {self.spam_docs}")
        print(f"   Ham messages : {self.ham_docs}")
        print(f"   Vocabulary size: {len(self.vocabulary)}\n")

    def predict(self, message):
        """
        Predict whether a message is spam or ham.

        Args:
            message (str): The text message to classify.

        Returns:
            tuple: (label, spam_probability, ham_probability)
        """
        tokens = self.preprocess(message)
        vocab_size = len(self.vocabulary)
        total_docs = self.spam_docs + self.ham_docs

        # Log prior probabilities
        log_prior_spam = math.log(self.spam_docs / total_docs)
        log_prior_ham = math.log(self.ham_docs / total_docs)

        # Log likelihoods using Laplace smoothing
        log_likelihood_spam = 0
        log_likelihood_ham = 0

        for token in tokens:
            spam_prob = (self.spam_word_counts[token] + 1) / (self.spam_total + vocab_size)
            ham_prob = (self.ham_word_counts[token] + 1) / (self.ham_total + vocab_size)
            log_likelihood_spam += math.log(spam_prob)
            log_likelihood_ham += math.log(ham_prob)

        score_spam = log_prior_spam + log_likelihood_spam
        score_ham = log_prior_ham + log_likelihood_ham

        # Convert log scores to probabilities
        max_score = max(score_spam, score_ham)
        exp_spam = math.exp(score_spam - max_score)
        exp_ham = math.exp(score_ham - max_score)
        total = exp_spam + exp_ham

        spam_prob_pct = round((exp_spam / total) * 100, 2)
        ham_prob_pct = round((exp_ham / total) * 100, 2)

        label = "SPAM" if score_spam > score_ham else "HAM"
        return label, spam_prob_pct, ham_prob_pct

    def evaluate(self, messages, labels):
        """
        Evaluate model accuracy on a test set.

        Args:
            messages (list of str): Test messages.
            labels (list of str): True labels.

        Returns:
            float: Accuracy percentage.
        """
        correct = 0
        print("📊 Evaluation Results:")
        print("-" * 60)
        for message, true_label in zip(messages, labels):
            pred_label, spam_pct, ham_pct = self.predict(message)
            status = "✅" if pred_label.lower() == true_label.lower() else "❌"
            print(f"{status} [{true_label.upper():4}] → [{pred_label:4}] | {message[:45]}")
            if pred_label.lower() == true_label.lower():
                correct += 1
        accuracy = (correct / len(labels)) * 100
        print("-" * 60)
        print(f"Accuracy: {correct}/{len(labels)} = {accuracy:.2f}%\n")
        return accuracy