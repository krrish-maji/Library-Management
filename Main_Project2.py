import tkinter 
from tkinter import *
from PIL import Image,ImageTk
#from Main_Project3 import display__books

class Library:
    def __init__(self,r):
        self.r=r
        self.r.title("Library Management System")
        self.r.geometry("1550x800+0+0")

        #img1
        img1=Image.open(r"C:\Users\vinit\AppData\Local\Programs\Python\Python312\Library_System\Library_Management_Pics\Lib1.jpg")
        img1=img1.resize((1550,140),Image.LANCZOS)
        self.pimg1=ImageTk.PhotoImage(img1)

        limg=Label(self.r,image=self.pimg1,bd=4,relief=RIDGE)
        limg.place(x=0,y=0,width=1550,height=160)

        #logo
        img2=Image.open(r"C:\Users\vinit\AppData\Local\Programs\Python\Python312\Library_System\Library_Management_Pics\Logo.png")
        img2=img2.resize((230,140),Image.LANCZOS)
        self.pimg2=ImageTk.PhotoImage(img2)

        limg=Label(self.r,image=self.pimg2,bd=4,relief=RIDGE)
        limg.place(x=0,y=0,width=230,height=160)

        #title
        ltitle=Label(self.r,text="Library Management System",font=("times new roman",30,"bold"),bg="#FAE3D9",fg="#2E8B57")
        ltitle.place(x=0,y=130,width=1550,height=45)
        
        #main frame
        mainf=Frame(self.r,bd=4,relief=RIDGE)
        mainf.place(x=0,y=185,width=1550,height=640)

        #menu
        ltitle=Label(mainf,text="Menu",font=("times new roman",20,"bold"),bg="black",fg="#FAE3D9")
        ltitle.place(x=0,y=0,width=230)

        #button_menu
        buttonf=Frame(mainf,bd=4,relief=RIDGE)
        buttonf.place(x=0,y=35,width=228,height=190)

        Button(buttonf, text="Display Books", width=22, font=("times new roman",15, "bold"),
               bg="black", fg="#FAE3D9", cursor="hand2").grid(row=0, column=0, pady=1)

        issue_btn=Button(buttonf,text="Issue Books",width=22,font=("times new roman",15,"bold"),bg="black",fg="#FAE3D9",cursor="arrow")
        issue_btn.grid(row=1,column=0,pady=1)

        submitbook_btn=Button(buttonf,text="Submit Book",width=22,font=("times new roman",15,"bold"),bg="black",fg="#FAE3D9",cursor="arrow")
        submitbook_btn.grid(row=2,column=0,pady=1,padx=0)

        logoutt_btn=Button(buttonf,text="Log Out",width=22,font=("times new roman",15,"bold"),bg="black",fg="#FAE3D9",cursor="arrow")
        logoutt_btn.grid(row=3,column=0,pady=1)

        #new image
        img3=Image.open(r"C:\Users\vinit\AppData\Local\Programs\Python\Python312\Library_System\Library_Management_Pics\Lib1.jpg")
        img3=img3.resize((1310,590),Image.LANCZOS)
        self.pimg3=ImageTk.PhotoImage(img3)

        limg3=Label(mainf,image=self.pimg3,bd=4,relief=RIDGE)
        limg3.place(x=225,y=0,width=1310,height=590)
        

if __name__=="__main__":
    r=Tk()
    obj=Library(r)
    r.mainloop()
