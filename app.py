#Import Modules
from tkinter import *
from tkinter import messagebox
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
insta_username = Entry(app,width=25)
insta_username.pack()

#func
def get_data():
    insta_obj = instaloader.Instaloader()
    insta_profile = instaloader.Profile.from_username(insta_obj.context,str(insta_username.get()))
    print(insta_profile.profile_pic_url)
    
    

#Button
Button(app,text="Sumbit",command=get_data).pack()


app.mainloop()