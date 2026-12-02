import random

# 1. Define Intents, Keywords, and Responses
intents = {
    "greeting": {
        "keywords": ["hi", "hello", "hey", "morning", "greetings"],
        "responses": ["Hello! Welcome to the Computer Engineering Department. How can I help you?"]
    },
    "admission": {
        "keywords": ["admission", "apply", "eligibility", "cutoff", "join", "enroll"],
        "responses": ["Admissions are based on CET/JEE scores. Visit the main office or college website to apply."]
    },
    "courses": {
        "keywords": ["course", "courses", "branch", "subject", "syllabus", "degree", "program"],
        "responses": ["We offer B.E. in Computer, IT, ENTC, and Mechanical Engineering."]
    },
    "fees": {
        "keywords": ["fee", "fees", "cost", "tuition", "payment", "scholarship"],
        "responses": ["The annual tuition fee is ₹95,000. EBC and merit scholarships are available."]
    },
    "timings": {
        "keywords": ["time", "timing", "hours", "open", "close", "schedule"],
        "responses": ["College timings are Monday to Friday, 9:00 AM to 5:00 PM."]
    },
    "placements": {
        "keywords": ["placement", "job", "company", "companies", "package", "recruit"],
        "responses": ["Our placement rate is 85% with top recruiters like TCS, Infosys, and Accenture."]
    },
    "goodbye": {
        "keywords": ["bye", "exit", "quit", "goodbye", "thanks", "thank you"],
        "responses": ["Goodbye! Feel free to reach out if you have more questions."]
    }
}

# 2. Function to detect intent and return a response
def get_response(user_input):
    # Convert input to lowercase for case-insensitive matching
    user_input = user_input.lower()
    
    # Check each intent and its associated keywords
    for intent, data in intents.items():
        for keyword in data["keywords"]:
            if keyword in user_input:
                return random.choice(data["responses"])
                
    # Default fallback response if no keyword matches
    return "Sorry, I didn't understand that. Please ask about admissions, courses, fees, timings, or placements."

# 3. Main Chat Loop
print("College Bot: Ask me anything about the college! (Type 'exit' to quit)\n")

while True:
    user_query = input("You: ")
    
    if user_query.lower() in ["exit", "quit", "bye"]:
        print("College Bot: Goodbye!")
        break
        
    reply = get_response(user_query)
    print("College Bot:", reply)
