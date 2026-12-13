#Import Modules
from tkinter import *
import instaloader

#App Window & Configs
app = Tk()
app.title("Instagram Data Downloader")
app.geometry("650x700")
app.maxsize(650,700)
app.minsize(650,700)

#Labal
Label(app,text="Enter Instagram Username :").pack()

#Input
insta_username = Entry(app,width=25).pack()

#Button
Button(app,text="Sumbit",command=)

app.mainloop()