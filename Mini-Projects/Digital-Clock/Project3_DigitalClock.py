#Digital clock by python:

import time #module
import tkinter as tk #library for GUI

root=tk.Tk()
root.title("Digital Clock")

def clock_time():
    string=time.strftime("%H:%M:%S %p \n %d-%m-%Y \n %A")
    label.config(text=string)
    label.after(1000, clock_time)


label=tk.Label(
    root,
    font=("ds-digital", 40),
    background="black",
    foreground="#39FF14"
)
label.pack(anchor="center")

clock_time()
root.mainloop()
