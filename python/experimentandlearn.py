import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

tk.Label(window, text="boom", bg="lightblue").pack(fill="both", expand=True)

window.mainloop()