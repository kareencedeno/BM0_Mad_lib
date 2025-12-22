from tkinter import * 
from tkinter import ttk
from tkinter import scrolledtext

root= Tk()
root.title("kareen's text editor")

root.geometry("300x150")
 
text_area = scrolledtext.ScrolledText(root,wrap = WORD, width = 40, height = 10,)
edit = Button(root, text="edit")

save= Button(root, text="save")

edit.pack()
save.pack()
text_area.pack()
root.mainloop()