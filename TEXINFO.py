import tkinter as tk
root = tk.Tk()
root.title("TEXINFO")
root.geometry("1000x500")
text= ""
length = ""
words = ""
def GET_INFO():
    global length
    global text
    global words
    text = inputtext.get().replace("\n", "")
    length = len(text)
    words = len(text.split())
    informations.config(text=("Length(space, newlines included): " + str(length) + "\nWords:" + str(words)))
    root.after(50, GET_INFO)
title = tk.Label(root, text="TEXINFO ----------------------------------------------------------------------------------------------------------", font=("arial", 50, "normal"))
description = tk.Label(root, text="free, opensource simple text informations using python and tkinter")
description.place(x=10, y=65)
title.place(x=0, y=0)
hint = tk.Label(root, text="Input text here:")
hint.place(x=30,y=100)
inputtext = tk.Entry(root, width=150)
inputtext.place(x=30, y=120)
informations = tk.Label(root, text="", justify="left", font=("arial", 20, "normal"))
informations.place(x=30, y=150)
root.after(50, GET_INFO)
root.mainloop()
