# dataset.py — Sample training and test data for the Spam Detector

TRAIN_MESSAGES = [
    # SPAM
    "Congratulations! You've won a $1000 Walmart gift card. Click here to claim now!",
    "FREE entry in our weekly competition to win FA Cup tickets. Text FA to 87121 to receive entry.",
    "URGENT: Your account has been compromised. Verify your details immediately at this link.",
    "You have been selected for a cash prize of $500. Call this number now.",
    "Buy cheap meds online! No prescription needed. Huge discounts on Viagra and more.",
    "Make money fast! Work from home and earn $5000 a week. Limited spots available.",
    "You are a winner! Claim your free iPhone 15 by clicking the link below.",
    "ALERT: Your bank account will be suspended. Update your info now to avoid closure.",
    "Hot singles in your area are waiting to meet you. Sign up for free today!",
    "Win a luxury vacation to the Bahamas! Enter now. No purchase necessary.",
    "Get rich quick! Invest in crypto and triple your money in 30 days.",
    "You have a pending package delivery. Click here to reschedule your delivery.",

    # HAM
    "Hey, are we still meeting for lunch tomorrow at noon?",
    "Can you send me the notes from today's Python class?",
    "Don't forget to submit the assignment before midnight.",
    "Happy birthday! Hope you have a wonderful day.",
    "I'll be a little late to the meeting. Start without me.",
    "The seminar starts at 10am in room 204. See you there.",
    "Could you please review my code and give feedback?",
    "Mom said dinner will be ready by 7. Don't be late!",
    "I finished reading the book you recommended. It was amazing!",
    "Let's catch up this weekend. It's been a while.",
    "The project deadline has been extended to next Friday.",
    "Your appointment is confirmed for Thursday at 3:00 PM.",
]

TRAIN_LABELS = [
    "spam", "spam", "spam", "spam", "spam", "spam",
    "spam", "spam", "spam", "spam", "spam", "spam",
    "ham", "ham", "ham", "ham", "ham", "ham",
    "ham", "ham", "ham", "ham", "ham", "ham",
]

TEST_MESSAGES = [
    "You've been selected for a free cruise! Call now to claim.",
    "Can you help me with the homework due tomorrow?",
    "Limited offer: Get 90% off on all products today only!",
    "Let's plan the trip for next month.",
    "Your PayPal account is locked. Verify now to avoid suspension.",
    "See you at the library after class.",
]

TEST_LABELS = [
    "spam", "ham", "spam", "ham", "spam", "ham"
]