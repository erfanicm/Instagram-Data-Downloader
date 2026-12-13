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

    #Profile Picture
    insta_profile = instaloader.Profile.from_username(insta_obj.context,str(insta_username.get()))
    print(insta_profile.profile_pic_url)

    #Followers & Following Count
    followers_count = insta_profile.followers()
    Label(app,text=f"Followers Count : {followers_count}").pack()
    following_count = insta_profile.followees()
    Label(app,text=f"Following Count : {following_count}").pack()

    #Biography
    biography = insta_profile.biography()
    Label(app,text=f"{biography}").pack()
    

#Button
Button(app,text="Sumbit",command=get_data).pack()

if __name__ == "__main__":
    app.mainloop()