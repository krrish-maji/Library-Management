from tkinter import *
from PIL import Image, ImageTk
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rishuk21",
    database="li"
)

class Main_Interface():
    def __init__(self, r):
        self.r = r
        self.r.title("Library Management System")
        self.r.geometry("1550x800+0+0")

        mainf = Frame(self.r, bd=0, relief=RIDGE)
        mainf.place(x=0, y=0, width=1550, height=800)

        # Image 1
        img_path = r"C:\Users\vinit\AppData\Local\Programs\Python\Python312\Library_System\Library_Management_Pics\Logo.png"
        img = Image.open(img_path)
        self.pimg = ImageTk.PhotoImage(img)

        limg = Label(self.r, image=self.pimg, bd=4, relief=RIDGE)
        limg.image = self.pimg  # 🔥 Store reference to prevent garbage collection
        limg.place(x=0, y=0, width=230, height=120)

        # Image 2
        img_path2 = r"C:\Users\vinit\AppData\Local\Programs\Python\Python312\Library_System\Library_Management_Pics\Lib2.jpg"
        img2 = Image.open(img_path2)
        self.pimg2 = ImageTk.PhotoImage(img2)

        limg2 = Label(mainf, image=self.pimg2, bd=0, relief=RIDGE)
        limg2.image = self.pimg2  # 🔥 Store reference
        limg2.place(x=225, y=0, width=1350, height=800)

        # Menu
        ltitle = Label(mainf, text="Menu", font=("times new roman", 20, "bold"), bg="black", fg="#FAE3D9")
        ltitle.place(x=0, y=130, width=225)

        # Button Menu
        buttonf = Frame(mainf, bd=4, relief=RIDGE)
        buttonf.place(x=0, y=163, width=225, height=190)

        signupp = Button(buttonf, text="SignUp", width=22, font=("times new roman", 15, "bold"),
                         bg="black", fg="#FAE3D9", cursor="hand2")
        signupp.grid(row=0, column=0, pady=1)

        login_btn = Button(buttonf, text="Login",width=22, font=("times new roman", 15, "bold"),
                           bg="black", fg="#FAE3D9", cursor="arrow")
        login_btn.grid(row=1, column=0, pady=1)

        staff_btn = Button(buttonf, text="Staff Login", width=22, font=("times new roman", 15, "bold"),
                           bg="black", fg="#FAE3D9", cursor="arrow")
        staff_btn.grid(row=2, column=0, pady=1, padx=0)


if __name__ == "__main__":
    r = Tk()
    obj = Main_Interface(r)
    r.mainloop()

