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
Label(app,text="Enter Instagram Username :",font=("Arial", 14, "bold")).pack()

#Input
insta_username = Entry(app,width=25,font=("Arial",11))
insta_username.pack(pady=10)

labels = []

#function clear labels
def clear_labels():
    for lbl in labels:
        lbl.destroy()
    labels.clear()


#function get_data
def get_data():
    #clear labels
    clear_labels()

    #insta_obj
    insta_obj = instaloader.Instaloader()

    #Insta_Profile_Data
    for t in range(3):
        try:
            insta_profile = instaloader.Profile.from_username(insta_obj.context,str(insta_username.get()))
            break
        except Exception as e:
            messagebox.showerror("Error",f"Attempt {t + 1} failed: {e}")
    else:
        messagebox.showerror("Error","Failed to retrieve Instagram profile after 3 attempts.")

        return

    #Full Name
    full_name = insta_profile.full_name
    full_name_label = Label(app,text=f"Full Name : {full_name}",font=("Arial",12,"bold"))
    full_name_label.pack(pady=10)
    labels.append(full_name_label)

    #Followers & Following Count
    followers_count = insta_profile.followers
    followers_count_label = Label(app,text=f"Followers Count : {followers_count}",font=("Arial",12,"bold"))
    followers_count_label.pack(pady=10)
    labels.append(followers_count_label)

    following_count = insta_profile.followees
    following_count_label = Label(app,text=f"Following Count : {following_count}",font=("Arial",12,"bold")).pack(pady=10)
    following_count_label.pack(pady=10)
    labels.append(following_count_label)

    #Biography
    biography = insta_profile.biography
    biography_label = Label(app,text=f"Biography : {biography}",font=("Arial",12,"bold"))
    biography_label.pack(pady=10)
    labels.append(biography_label)

    #Verified Authentication Status & Page Status
    page_status = insta_profile.is_private
    if page_status:
        page_status_label = Label(app,text="Page Status : This Account is Private.",font=("Arial",12,"bold"))
        page_status_label.pack(pady=10)
        labels.append(page_status_label)
    else:
        page_status_label = Label(app,text="Page Status : This account is not Private.",font=("Arial",12,"bold"))
        page_status_label.pack(pady=10)
        labels.append(page_status_label)

    verified_status = insta_profile.is_verified
    if verified_status:
        verified_status_label = Label(app,text="Verified Authentication Status : This Account is Verified.",font=("Arial",12,"bold"))
        verified_status_label.pack(pady=10)
        labels.append(verified_status_label)
    else:
        verified_status_label = Label(app,text="Verified Authentication Status : This account is not verified.",font=("Arial",12,"bold"))
        verified_status_label.pack(pady=10)
        labels.append(verified_status_label)


    #Profile Picture
    profile_pic_titel = Label(app,text="Profile Picture :",font=("Arial",12,"bold"))
    profile_pic_titel.pack(pady=10)
    labels.append(profile_pic_titel)
    profile_picture = insta_profile.profile_pic_url
    try:
        result = requests.get(profile_picture, timeout=10)
        result.raise_for_status()
        img = Image.open(BytesIO(result.content)).resize((200, 200))
        photo = ImageTk.PhotoImage(img)
        lbl = Label(app, image=photo)
        lbl.image = photo
        lbl.pack(pady=10)
        labels.append(lbl)
    except requests.exceptions.RequestException as e :
        messagebox.showerror("Error"f"Failed to load profile picture : {e}")
        return

#Button
Button(app,text="Sumbit",command=get_data,font=("Arial",10,"bold")).pack(ipadx=25,ipady=2.5,pady=10)

if __name__ == "__main__":
    app.mainloop()