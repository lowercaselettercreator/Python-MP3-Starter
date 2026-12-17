import tkinter as tk
import pygame
pygame.mixer.init()
from PIL import Image, ImageTk
import time

def openimage():
    img = ImageTk.PhotoImage(file="python/R.png")
    label.config(image=img)
    label.image = img

def playmusic():
    pygame.mixer.music.load("music/Air raid siren.mp3")
    pygame.mixer.music.play()


window = tk.Tk()
window.geometry("1000x1000")

label = tk.Label(window)
label.pack(pady=20)

entry = tk.Entry(window)
entry.pack(pady=10)

button_row = tk.Frame(window)
button_row.pack(pady=10)
tk.Button(button_row, text="chicken", command=playmusic).pack(side="left", ipadx=50, ipady=20)

window.mainloop()



