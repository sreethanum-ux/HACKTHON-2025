import tkinter as tk
from tkinter import scrolledtext

# Your name here 👇
your_name = "John"  # <-- Change this to your name!

# Predefined responses
def get_bot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return f"Hello! Hi, {your_name}! How can I assist you with campus information today?"
    
    elif "schedule" in user_input and "today" in user_input:
        return "Today's schedule:\n- 9 AM: Data Science\n- 11 AM: AI Ethics\n- 2 PM: Web Development"
    
    elif "schedule" in user_input and "week" in user_input:
        return "The weekly schedule is available on the student portal."

    elif "library" in user_input and "services" in user_input:
        return "Library services include book borrowing, study rooms, digital access, and printing."

    elif "library" in user_input and "timing" in user_input:
        return "Library is open 8 AM - 10 PM on weekdays, 10 AM - 6 PM on weekends."

    elif "borrow" in user_input and "book" in user_input:
        return "You can borrow books using your student ID at the front desk or online."

    elif "sports" in user_input:
        return "Sports facilities include gym, basketball court, and swimming pool. Booking via campus app."

    elif "cafeteria" in user_input:
        return "Cafeteria hours: 7 AM - 8 PM."

    elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
        return f"Goodbye, {your_name}! Have a great day on campus."

    else:
        return "Sorry, I didn't understand that. Try asking about schedules, library, or facilities."

# GUI setup
def send_message():
    user_input = user_entry.get()
    if user_input.strip() == "":
        return
    
    chat_window.config(state='normal')
    chat_window.insert(tk.END, "You: " + user_input + '\n')
    
    bot_response = get_bot_response(user_input)
    chat_window.insert(tk.END, "Bot: " + bot_response + '\n\n')
    chat_window.config(state='disabled')

    user_entry.delete(0, tk.END)

# Main window
root = tk.Tk()
root.title("🏫 Campus Chatbot")

# Chat display area
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', width=60, height=20)
chat_window.pack(padx=10, pady=10)

# Input area
user_entry = tk.Entry(root, width=50)
user_entry.pack(padx=10, pady=5, side=tk.LEFT, expand=True)

send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack(padx=10, pady=5, side=tk.RIGHT)

# Start the GUI loop
root.mainloop()
