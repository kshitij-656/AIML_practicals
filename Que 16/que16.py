# 1. Import libraries
import re

from sklearn.feature_extraction.text import TfidfVectorizer


# 2. Store keywords, example questions and answers
FAQ = {
    "admissions": {
        "keywords": ("admission", "admissions", "apply", "eligibility", "application"),
        "examples": ("How do I apply to the college?", "What documents do I need to enroll?",
                     "When are applications open?", "Who is eligible for admission?"),
        "answer": "The admissions office publishes deadlines, eligibility and required documents.",
    },
    "fees": {
        "keywords": ("fee", "fees", "tuition", "payment", "scholarship"),
        "examples": ("How much does the course cost?", "Can I pay my tuition online?",
                     "Where can I see the fee structure?", "Are scholarships available?"),
        "answer": "Ask the accounts office for the current fee schedule and payment options.",
    },
    "timetable": {
        "keywords": ("timetable", "schedule", "lecture", "class timings"),
        "examples": ("When is my next lecture?", "What time does class start?",
                     "Where can I find my timetable?", "How do I check my class schedule?"),
        "answer": "Check the department notice board or student portal for your class timetable.",
    },
    "library": {
        "keywords": ("library", "book", "books", "borrow"),
        "examples": ("Where can I borrow a book?", "Can I renew these books?",
                     "What time does the library open?", "Where can I study quietly?"),
        "answer": "The library desk can help with opening hours, borrowing and renewals.",
    },
    "exams": {
        "keywords": ("exam", "exams", "results", "hall ticket"),
        "examples": ("Where can I find the exam dates?", "How do I download my hall ticket?",
                     "When will the results come out?", "What is the exam schedule?"),
        "answer": "The examination cell publishes exam dates, hall ticket notices and results.",
    },
    "contact": {
        "keywords": ("contact", "phone", "email", "department office"),
        "examples": ("How can I reach the department office?", "Who can I speak to at the college?",
                     "What is the department phone number?", "Can I email the department?"),
        "answer": "Use the contact directory on your college website to reach the department office.",
    },
}
FALLBACK = "Try a question about admissions, fees, the timetable, the library, exams or contacts."


# 3. Clean the message and match keywords
def normalize(message):
    return " ".join(re.findall(r"[a-z0-9]+", message.lower()))


def keyword_intent(message):
    text = f" {normalize(message)} "
    scores = {
        topic: sum(f" {word} " in text for word in entry["keywords"])
        for topic, entry in FAQ.items()
    }
    highest = max(scores.values())
    matches = [topic for topic, count in scores.items() if count == highest]
    return matches[0] if highest and len(matches) == 1 else None


# 4. Learn TF-IDF features and match the closest example
def train_intents():
    topics, questions = [], []
    for topic, entry in FAQ.items():
        for question in entry["examples"]:
            topics.append(topic)
            questions.append(normalize(question))

    tfidf = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    examples = tfidf.fit_transform(questions)
    return tfidf, examples, topics


def match_intent(message, model):
    tfidf, examples, topics = model
    query = tfidf.transform([normalize(message)])
    # The dot product of normalized TF-IDF vectors gives cosine similarity.
    scores = (examples @ query.T).toarray().ravel()
    best = scores.argmax()
    if scores[best] >= 0.25:
        return topics[best]
    return None


# 5. Choose an answer using the selected matching mode
def reply(message, mode, model):
    topic = None
    if mode != "intent":
        topic = keyword_intent(message)
    if topic is None and mode != "keyword":
        topic = match_intent(message, model)
    return FAQ[topic]["answer"] if topic else FALLBACK

# 6. Ask questions until the user types bye
model = train_intents()
mode = input("Matching mode (keyword, intent, both) [both]: ").strip().lower() or "both"
while mode not in ("keyword", "intent", "both"):
    mode = input("Enter keyword, intent or both: ").strip().lower()

print("College FAQ chatbot. Type 'bye' to exit.")
while True:
    try:
        message = input("You: ").strip()
    except EOFError:
        break
    if normalize(message) in {"bye", "quit", "exit"}:
        print("Bot: Goodbye!")
        break
    if message:
        print("Bot:", reply(message, mode, model))
