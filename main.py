from tkinter import *
def click(event):
    global scvalue
    text = event.widget.cget("text")
    if text == "=":
        if scvalue.get().isdigit():
            value = int(scvalue.get())
        else:
            value = eval(screen.get())

            scvalue.set(value)
            screen.update()

    elif text == "C":
        scvalue.set("")
        screen.update()

    else :
          scvalue.set(scvalue.get() + text)
          screen.update()

def backspace():
    current = scvalue.get()
    scvalue.set(current[:-1])

root = Tk()
root.geometry("500x500")
root.title("CALCY")
scvalue = StringVar()
scvalue.set("")
screen =  Entry(root, textvariable=scvalue,font=("Arial", 20))
screen.pack(fill= X, ipady=40 , ipadx=40,padx=40)

f = Frame(root , bg = "white")
f.pack()
b = Button(f,text="9",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="8",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="7",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)
f.pack()

f = Frame(root , bg = "white")
b = Button(f,text="6",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="5",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="4",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)
f.pack()

f = Frame(root , bg = "white")
b = Button(f,text="3",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="2",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="1",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)
f.pack()

f = Frame(root , bg = "white")
b = Button(f,text="0",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="00",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="+",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)
f.pack()

f = Frame(root , bg = "white")
b = Button(f,text="-",padx=25,pady=25,font=("Arial", 20))
b.pack(side= RIGHT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="*",padx=25,pady=25,font=("Arial", 20))
b.pack(side= RIGHT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="/",padx=25,pady=25,font=("Arial", 20))
b.pack(side= RIGHT , pady=10, padx=10)
b.bind("<Button-1>", click)
f.pack()

f = Frame(root , bg = "white")
b = Button(f,text="C",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="=",padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)
b.bind("<Button-1>", click)

b = Button(f,text="⌫",command=backspace,padx=25,pady=25,font=("Arial", 20))
b.pack(side= LEFT , pady=10, padx=10)



f.pack()
root.mainloop()






