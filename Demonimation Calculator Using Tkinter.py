from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title('Denomination Counter')
root.geometry('650x400')

upload = Image.open("Money Picture.jpeg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg='light blue')
label.place(x=180, y=20)

label1 = Label(root,
               text="Lets get started!",
               bg='light blue')
label1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    MsgBox = messagebox.showinfo(
    "Alert", "Do you want to calculate the denomination count?")
    if MsgBox == 'ok':
        topwin()

button1 = Button(root,
                 text="Lets get started!",
                 bg='brown',
                 fg='white')
button1.place(x=260, y=360)

def topwin():
    top = TopLevel()
    top.title("Denominations Calculator")
    top.confuigre(bg='light grey')
    top.geometry('600x350+50+50')

label = Label(top, text="Enter total amount:", bg='light grey')
entry = Entry(top)
lbl = Label(top, text="Here are the number of notes for each demonimation:", bg='light grey')

l1 = Label(top, text=)
l2 = Label(top)
l3 = Label(top)