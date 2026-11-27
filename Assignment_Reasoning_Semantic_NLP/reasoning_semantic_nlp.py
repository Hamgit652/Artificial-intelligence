"""Assignment - Logical Reasoning, Semantic Networks and NLP
Student: Fadili Hamza (26010527)"""
import re

# ---------------- Part A: rule-based classification ----------------
def classify_message(tweet):
    tweet = tweet.lower()
    if "cancelled" in tweet or "delayed" in tweet:
        return "Service Complaint"
    elif "what time" in tweet or "departure" in tweet:
        return "Information Request"
    else:
        return "Other"

def is_prioritised(category):
    # Rule 2: a service complaint must be prioritised for support
    return category == "Service Complaint"

tweet_a = "My flight has been cancelled"
tweet_b = "What time does flight AB123 depart?"
print("=== Part A ===")
for name, t in [("Tweet A", tweet_a), ("Tweet B", tweet_b)]:
    cat = classify_message(t)
    print(f"{name}: {cat} | prioritised: {is_prioritised(cat)}")

# ---------------- Part B: semantic network ----------------
semantic_network = [
    ("Airline", "operates", "Flight"),
    ("Passenger", "books", "Flight"),
    ("Flight", "has", "Destination"),
    ("Flight", "has", "Departure Time"),
    ("Flight", "can be", "Delayed"),
    ("Flight", "can be", "Cancelled"),
    ("Delay", "may cause", "Passenger Complaint"),
    ("Passenger", "makes", "Passenger Complaint"),
]
print("\n=== Part B ===")
for relationship in semantic_network:
    print(relationship)

# simple query on the network: everything linked to "Flight"
print("Facts about Flight:", [f"{r} {o}" for s, r, o in semantic_network if s == "Flight"])

# ---------------- Part C: preprocessing ----------------
def preprocess_text(text):
    text = re.sub(r"@\w+", "USER", text)          # usernames -> USER
    text = re.sub(r"https?://\S+", "URL", text)   # links -> URL
    text = text.lower()                           # lowercase
    text = re.sub(r"\s+", " ", text).strip()      # extra whitespace
    return text

tweet = "@SkyAir   My flight is NOT good!  It was delayed again.  https://airline.example"
print("\n=== Part C ===")
print(preprocess_text(tweet))
