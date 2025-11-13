from tkinter import *

window = Tk()
window.title("Length Conventer App (Inches to CM)")
window.geometry("400x400")

frame = Frame(master=window, height=250, width=350, bg="#C3F2FA")
lbl = Label(master=frame, height=2, width=15, text="Centemeters", bg="forest green", fg="white")
lbl2 = Label(master=frame, height=1, width=15, text="Inches ->", bg="dark orange", fg="white")
entry1 = Entry(master=frame)

def converter():
    inches = entry1.get()

    global Message
    greet = "Hello, here is the conversion "
    message = float(inches)*2.54

    text_box.insert(END, greet)
    text_box.insert(END, message)

text_box = Text(height = 3, width=45)
btn = Button(command=converter, master=frame, width=25, height=2, bg="forest green", fg="white", text="Convert")

frame.pack()
lbl2.place(x=25, y=25)
entry1.place(x=150, y=25)
btn.place(x=50, y=100)
text_box.pack()

window.mainloop()