#Import Modules
from tkinter import *
from tkinter import messagebox
import instaloader
from PIL import Image, ImageTk
import requests
from io import BytesIO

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
    #insta_obj
    insta_obj = instaloader.Instaloader()

    #Insta_Profile_Data
    for t in range(3):
        try:
            insta_profile = instaloader.Profile.from_username(insta_obj.context,str(insta_username.get()))
            break
        except Exception as e:
            messagebox.showerror(f"Attempt {t + 1} failed: {e}")
    else:
        messagebox.showerror("Error","Failed to retrieve Instagram profile after 3 attempts.")

        return

    #Full Name
    full_name = insta_profile.full_name()
    Label(app,text=f"Full Name : {full_name}")

    #Followers & Following Count
    followers_count = insta_profile.followers()
    Label(app,text=f"Followers Count : {followers_count}").pack()
    following_count = insta_profile.followees()
    Label(app,text=f"Following Count : {following_count}").pack()

    #Biography
    biography = insta_profile.biography()
    Label(app,text=f"{biography}").pack()

    #Verified Authentication Status & Page Status
    page_status = insta_profile.is_privates()
    if page_status():
        Label(app,text="Page Status : This Account is Private.")
    else:
        Label(app,text="Page Status : This account is not Private.")

    verified_status = insta_profile.is_verified()
    if verified_status():
        Label(app,text="Verified Authentication Status : This Account is Verified.")
    else:
        Label(app,text="Verified Authentication Status : This account is not verified.")


    #Profile Picture
    profile_picture = insta_profile.profile_pic_url()
    try:
        result = requests.get(profile_picture)
    except requests.exceptions.RequestException as e :
        messagebox.showerror(f"Failed to load profile picture : {e}")

    img = Image.open(BytesIO(result.content))
    img = img.resize(200,200)
    photo = ImageTk.PhotoImage(img)
    Label(app,image=photo)


#Button
Button(app,text="Sumbit",command=get_data).pack()

if __name__ == "__main__":
    app.mainloop()