import tkinter as tk

# 1. Create the blank window (your bedroom)
root = tk.Tk()
root.title("My Photo Album")

# 2. Load the picture file (the photograph)
# Replace "your_image.png" with the exact name of your picture file
my_picture = tk.PhotoImage(file="python/R.png")

# 3. Put the picture inside a frame (the Label)
picture_frame = tk.Label(root, image=my_picture)

# 4. Hang the frame on the wall (pack it into the window)
picture_frame.pack()

# 5. Keep the window open
root.mainloop()
