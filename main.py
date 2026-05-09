from tkinter import *
import pandas as pd
import random

try:
    data = pd.read_csv("data/Words to learn.csv")
except:
    data = pd.read_csv("data/German Top 1000 Words.csv")
finally:
    data_dict = data.to_dict(orient="records")

current_card = None

def next_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(data_dict)
    german_word = current_card["German"]
    canvas.itemconfig(word,text=german_word,fill="black")
    canvas.itemconfig(title,text="German",fill="black")
    canvas.itemconfig(canvas_image,image=card_front_img)
    flip_timer = window.after(3000,flip_card)

def flip_card():
    canvas.itemconfig(title,text="English",fill="white")
    canvas.itemconfig(canvas_image,image=card_back_img)
    english_word = current_card["English"]
    canvas.itemconfig(word,text=english_word,fill="white")

def is_known():
    global current_card
    data_dict.remove(current_card)
    new_data = pd.DataFrame(data_dict)
    new_data.to_csv("data/Words to learn.csv", index=False)
    next_card()
    
#-----------------------------USER INTERFACE-----------------------------#

BACKGROUND_COLOR = "#B1DDC6"

window = Tk()
window.title("Flash Card project")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer = window.after(3000,flip_card)

canvas = Canvas(width=800,height=526)
canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)
card_front_img = PhotoImage(file="images/card_front.png")
card_back_img = PhotoImage(file="images/card_back.png")

canvas_image = canvas.create_image(400,263,image=card_front_img)
title = canvas.create_text(400,138,text="",font=("Ariel",30,"italic"))
word = canvas.create_text(400,263,text="",font=("Ariel",45,"bold"))
canvas.grid(row=0,column=0,columnspan=2)

wrong_image = PhotoImage(file="images/wrong.png")
unknown_button = Button(image=wrong_image,highlightthickness=0,command=next_card)
unknown_button.grid(row=1,column=0)

right_image = PhotoImage(file="images/right.png")
check_button = Button(image=right_image,highlightthickness=0,command=is_known)
check_button.grid(row=1,column=1)

next_card()


window.mainloop()