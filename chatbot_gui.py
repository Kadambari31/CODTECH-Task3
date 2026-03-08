import tkinter as tk
from nltk.tokenize import word_tokenize

def chatbot_response():
    user_input = entry.get().lower()
    tokens = word_tokenize(user_input)

    if "hello" in tokens or "hi" in tokens:
        response = "Hello! How can I help you?"

    elif "name" in tokens:
        response = "I am CodTech AI Chatbot."

    elif "python" in tokens:
        response = "Python is a programming language used for AI and web development."

    elif "ai" in tokens:
        response = "AI means Artificial Intelligence."

    elif "nlp" in tokens:
        response = "NLP stands for Natural Language Processing."

    elif "bye" in tokens:
        response = "Goodbye! Have a nice day."

    else:
        response = "Sorry, I don't understand."

    chat_log.insert(tk.END, "You: " + user_input + "\n")
    chat_log.insert(tk.END, "Bot: " + response + "\n\n")

    entry.delete(0, tk.END)

window = tk.Tk()
window.title("AI Chatbot")

chat_log = tk.Text(window, height=20, width=50)
chat_log.pack()

entry = tk.Entry(window, width=40)
entry.pack()

send_button = tk.Button(window, text="Send", command=chatbot_response)
send_button.pack()

window.mainloop()