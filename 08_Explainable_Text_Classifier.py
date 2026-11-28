# Practical 8: Mini AI application - explainable text classification.
# A small keyword-based spam detector with a simple chatbot response.
# This is a transparent teaching demo, not a production spam filter.

SPAM_WORDS = {"win", "prize", "claim", "free", "cash", "urgent", "offer"}
HAM_WORDS = {"meeting", "class", "assignment", "project", "notes", "schedule"}

def classify_text(message):
    words = {word.strip(".,!?").lower() for word in message.split()}
    spam_hits = sorted(words & SPAM_WORDS)
    ham_hits = sorted(words & HAM_WORDS)
    label = "SPAM" if len(spam_hits) > len(ham_hits) else "NOT SPAM"
    explanation = []
    if spam_hits:
        explanation.append("spam indicators: " + ", ".join(spam_hits))
    if ham_hits:
        explanation.append("ordinary-message indicators: " + ", ".join(ham_hits))
    if not explanation:
        explanation.append("no known keywords matched")
    return label, explanation

def chatbot(message):
    text = message.lower()
    if "hello" in text or "hi" in text:
        return "Hello! I can classify a short message as spam or not spam."
    if "how" in text and "work" in text:
        return "I compare message words with two visible keyword lists."
    return "Enter a message and I will show its predicted class and explanation."

if __name__ == "__main__":
    print("EXPLAINABLE MESSAGE CLASSIFIER")
    print("Ethics: keyword rules can make mistakes and may be biased.")
    print("Avoid entering private or sensitive information.")
    message = input("Enter a message: ")
    label, reasons = classify_text(message)
    print("Prediction:", label)
    print("Explanation:", "; ".join(reasons))
    print("Chatbot:", chatbot(message))
    print("Limitation: this demo uses fixed keywords, not a trained language model.")
