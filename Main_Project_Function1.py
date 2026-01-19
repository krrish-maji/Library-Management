import tkinter 
from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rishuk21",
    database="li"
)

class loggin:
    def __init__(self,r):
       self.r=r
       self.r.title("Log In")
       self.r.geometry("1295x550+230+220")


       #title
       ltitle=Label(self.r,text="Login",font=("times new roman",18,"bold"),bg="black",fg="#FAE3D9")
       ltitle.place(x=0,y=0,width=1295,height=50)

if __name__=="__main__":
    r=Tk()
    obj=loggin(r)
    r.mainloop()
