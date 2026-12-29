from difflib import get_close_matches

faqs = {
    "what is codealpha": "CodeAlpha is a platform that provides internships in AI, Web Development and more.",
    "how long is internship": "The internship duration is usually 1 month.",
    "how to submit task": "Upload your project on GitHub and submit the GitHub link.",
    "what is ai": "AI means Artificial Intelligence, machines that can learn and think like humans.",
    "hello": "Hello! How can I help you?",
    "bye": "Goodbye! Have a nice day."
}

print("=== CodeAlpha FAQ Chatbot ===")
print("Type your question, exit likho band karne ke liye")

while True:
    q = input("\nYou: ").lower()
    if q == "exit":
        break
    match = get_close_matches(q, faqs.keys(), n=1, cutoff=0.5)
    if match:
        print("Bot:", faqs[match[0]])
    else:
        print("Bot: Sorry, I don't understand. Try another question.")