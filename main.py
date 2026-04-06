# main.py — Run the Spam Detector

from spam_detector import SpamDetector
from dataset import TRAIN_MESSAGES, TRAIN_LABELS, TEST_MESSAGES, TEST_LABELS


def main():
    print("=" * 60)
    print("        🛡️  SPAM DETECTOR — Naive Bayes Classifier")
    print("=" * 60 + "\n")

    # Step 1: Initialize the detector
    detector = SpamDetector()

    # Step 2: Train on dataset
    print("🔧 Training the model...\n")
    detector.train(TRAIN_MESSAGES, TRAIN_LABELS)

    # Step 3: Evaluate on test data
    detector.evaluate(TEST_MESSAGES, TEST_LABELS)

    # Step 4: Interactive prediction
    print("=" * 60)
    print("  💬 Try it yourself! Type a message to check if it's spam.")
    print("  Type 'quit' to exit.\n")

    while True:
        user_input = input("Enter message: ").strip()
        if user_input.lower() in ('quit', 'exit', 'q'):
            print("\n👋 Goodbye!")
            break
        if not user_input:
            print("⚠️  Please enter a valid message.\n")
            continue

        label, spam_pct, ham_pct = detector.predict(user_input)

        print(f"\n  🔍 Prediction : {label}")
        print(f"  📈 Spam Score : {spam_pct}%")
        print(f"  📉 Ham Score  : {ham_pct}%")

        if label == "SPAM":
            print("  ⚠️  This message looks like SPAM!")
        else:
            print("  ✅ This message looks safe (HAM).")
        print()


if __name__ == "__main__":
    main()