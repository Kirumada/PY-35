from tkinter import *

root=Tk()
root.geometry("400x300")
root.title("main")

def topwin():
    top=Toplevel()
    top.geometry("180x180")
    top.title("top level")
    l2=Label(top, text="This is a Top Level Window")
    l2.pack()

    top.mainloop()

l=Label(root, text="This is root Window")    
btn=Button(root, text="Click here to open another window", command=topwin)


l.pack()
btn.pack()