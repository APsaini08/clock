import tkinter as tk
import time

# Function to update time
def update_time():
    current_time = time.strftime("%H:%M:%S")  # Get current time in HH:MM:SS
    label.config(text=current_time)  # Update label text
    root.after(1000, update_time)    # Call this function again after 1 second

# Create main window
root = tk.Tk()
root.title("Digital Clock")

# Create a label for the clock
label = tk.Label(root, font=("Arial", 50), bg="black", fg="lime")
label.pack(padx=20, pady=20)

# Start the clock
update_time()

# Run the application
root.mainloop() 
