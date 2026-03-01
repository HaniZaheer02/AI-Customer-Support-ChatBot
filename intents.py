from difflib import SequenceMatcher

# Training examples (AI learning style)
intents = {
    "pricing": {
        "examples": [
            "what is price",
            "how much cost",
            "pricing plans",
            "your charges",
            "subscription cost",
            "do you have packages"
        ],
        "response": "Our pricing starts from $10/month depending on your business needs."
    },

    "services": {
        "examples": [
            "what services do you offer",
            "what do you provide",
            "your products",
            "what solutions you give",
            "company services"
        ],
        "response": "We offer AI chatbots, automation solutions, DevOps services, and cloud deployment."
    },

    "onboarding": {
        "examples": [
            "how to start",
            "how onboarding works",
            "setup process",
            "how can i begin",
            "getting started"
        ],
        "response": "After signup, onboarding takes less than 24 hours with guided setup support."
    },

    "support": {
        "examples": [
            "i need help",
            "contact support",
            "customer service",
            "technical issue",
            "can someone help me"
        ],
        "response": "Our support team is available 24/7. I can connect you with a human agent if needed."
    }
}


# similarity checker (AI-like understanding)
def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def detect_intent(user_message):
    user_message = user_message.lower()

    best_match = None
    best_score = 0

    for intent, data in intents.items():
        for example in data["examples"]:
            score = similarity(user_message, example)

            if score > best_score:
                best_score = score
                best_match = intent

    return best_match, best_score