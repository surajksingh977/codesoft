import tkinter as tk
import random

# Simple responses
responses = {
    "hi": ["Hello!", "Hi there!", "Hey!"],
    "how are you": ["I'm a bot, I'm always fine!", "Doing great, thanks!", "I'm here to help!"],
    "what is your name": ["I'm PyBot!", "You can call me PyBot.", "PyBot at your service!"],
    "bye": ["Goodbye!", "See you later!", "Bye!"]
}

def chatbot_response(message):
    message = message.lower()
    for key in responses:
        if key in message:
            return random.choice(responses[key])
    return "Sorry, I don't understand that."

# Function to handle sending message
def send_message():
    user_msg = user_entry.get()
    if user_msg.strip() == "":
        return
    chat_log.config(state='normal')
    chat_log.insert(tk.END, "You: " + user_msg + "\n")
    reply = chatbot_response(user_msg)
    chat_log.insert(tk.END, "PyBot: " + reply + "\n\n")
    chat_log.config(state='disabled')
    chat_log.yview(tk.END)
    user_entry.delete(0, tk.END)

# GUI setup
root = tk.Tk()
root.title("PyBot - AI Chatbot")
root.geometry("500x500")

chat_log = tk.Text(root, bd=1, bg="lightyellow", font=("Arial", 14), state='disabled')
chat_log.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

user_entry = tk.Entry(root, font=("Arial", 14))
user_entry.pack(padx=10, pady=10, fill=tk.X)
user_entry.bind("<Return>", lambda event: send_message())  # Enter key to send

send_button = tk.Button(root, text="Send", font=("Arial", 14), command=send_message)
send_button.pack(padx=10, pady=5)

root.mainloop()
