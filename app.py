import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

from chatbot import CustomerServiceChatbot


bot = CustomerServiceChatbot()


def current_time():
    return datetime.now().strftime("%H:%M")


def add_message(sender, message):

    chat_area.config(state=tk.NORMAL)

    if sender == "You":
        chat_area.insert(
            tk.END,
            f"\n🧑 You ({current_time()}):\n{message}\n",
            "user"
        )
    else:
        chat_area.insert(
            tk.END,
            f"\n🤖 Bot ({current_time()}):\n{message}\n",
            "bot"
        )

    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)


def send_message(event=None):

    user_message = message_entry.get().strip()

    if user_message == "":
        return

    add_message("You", user_message)

    response = bot.get_response(user_message)

    add_message("Bot", response)

    message_entry.delete(0, tk.END)


def clear_chat():

    chat_area.config(state=tk.NORMAL)
    chat_area.delete(1.0, tk.END)
    chat_area.config(state=tk.DISABLED)

    add_message(
        "Bot",
        "Hello! Welcome to SUN Customer Support.\nHow can I help you today?"
    )



root = tk.Tk()

root.title("Customer Service Chatbot")
root.geometry("750x600")
root.configure(bg="#EAF4FC")

# Title

title = tk.Label(
    root,
    text="Customer Service Chatbot",
    font=("Segoe UI", 18, "bold"),
    bg="#1976D2",
    fg="white",
    pady=10
)

title.pack(fill=tk.X)


chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Segoe UI", 11),
    bg="white",
    fg="black",
    state=tk.DISABLED
)

chat_area.pack(
    padx=15,
    pady=15,
    fill=tk.BOTH,
    expand=True
)

chat_area.tag_config("user", foreground="blue")
chat_area.tag_config("bot", foreground="green")


bottom = tk.Frame(root, bg="#EAF4FC")
bottom.pack(fill=tk.X, padx=10, pady=10)

message_entry = tk.Entry(
    bottom,
    font=("Segoe UI", 12)
)

message_entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=(0, 10)
)

message_entry.bind("<Return>", send_message)

send_btn = tk.Button(
    bottom,
    text="Send",
    command=send_message,
    bg="#1976D2",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=10
)

send_btn.pack(side=tk.LEFT)

clear_btn = tk.Button(
    root,
    text="Clear Chat",
    command=clear_chat,
    bg="#E53935",
    fg="white",
    font=("Segoe UI", 11, "bold")
)

clear_btn.pack(pady=(0, 10))

clear_chat()

root.mainloop()