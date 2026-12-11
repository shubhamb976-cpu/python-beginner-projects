#Create a photo album application.

import tkinter as tk
from PIL import Image, ImageTk
import time

#Main application window:

root=tk.Tk()
root.title("Photo Album Slideshow")
root.geometry("700x700")

#List of Image path:

image_path=[
    r"C:\Users\Shubhaam\Pictures\wallpaper\01_Lord_Hanuman_Meditation_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\01_Lord_Shiva_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\02_Lord_Ganesha_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\02_Lord_Hanuman_Moonlight_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\03_Lord_Hanuman_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\03_Shri_Ram_Stone_Inscription_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\04_Jai_Shri_Ram_Temple_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\04_Lord_Krishna_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\05_Lord_Hanuman_Portrait_1920x1080.jpg",
    r"C:\Users\Shubhaam\Pictures\wallpaper\05_Shiva_Meditation_1920x1080.jpg"
]

image_size= (700, 700)
images= []

for path in image_path:
    img=Image.open(path)
    img=img.resize(image_size)
    images.append(img) #adding each image in the list


#convert PIL images to tkinter compatible images:

photo_images= []

for img in images:
    photo=ImageTk.PhotoImage(img)
    photo_images.append(photo)


#Image display area:

Image_label= tk.Label(root)
Image_label.pack(pady=20)

#Slideshow function:

def slideshow():
    for photo in photo_images:
        Image_label.config(image=photo)
        Image_label.image= photo
        root.update()
        time.sleep(2)  # Display each image for 2 seconds


#Button for slideshow:

play_button= tk.Button(
    root,
    text="Play the slideshow",
    font=("Helvetica", 16),
    command=slideshow

)

play_button.pack(pady=20)

root.mainloop()
