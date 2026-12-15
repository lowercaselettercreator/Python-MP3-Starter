import tkinter as tk
import pygame
pygame.mixer.init()
import time
from PIL import Image, ImageTk

def playmusic():
    # this plays music
    g = entry.get()
    pygame.mixer.music.load(f"music\{g}.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy:
        time.sleep(0.1)


window = tk.Tk()
window.geometry("300x200")


entry = tk.Entry(window)
entry.pack(pady=10)
button_row = tk.Frame(window)
button_row.pack(pady=10)
tk.Button(button_row, text="play music lol", command=testfunction).pack(side="left", ipadx=50, ipady=20)

picture = tk.PhotoImage(file="python/R.png")
pictureframe = tk.Label(window, image=picture)
pictureframe.pack()

window.mainloop()