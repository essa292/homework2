import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Custom Event Demo")
root.geometry("400x400")

# Create a canvas to hold the sprite
canvas = tk.Canvas(root, width=300, height=300, bg="white")
canvas.pack(pady=20)

# Create a sprite (represented as a rectangle)
sprite = canvas.create_rectangle(100, 100, 200, 200, fill="blue")

# Define the custom event function
def change_color():
    canvas.itemconfig(sprite, fill="red")

# Button to trigger the custom event
event_button = tk.Button(root, text="Trigger Custom Event", command=change_color)
event_button.pack()

# Run the app
root.mainloop()