import tkinter 
from tkinter import *
from PIL import Image,ImageTk
from tkinter import ttk 
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rishuk21",
    database="li"
)

listBoooks=[]





c=mydb.cursor()
c.execute("select book_name from book")
for i in c:
    listBoooks.append(i)
print(listBoooks)
mydb.commit()
c.close()

class booksss:
    def __init__(self,r):
        self.r=r
        self.r.title("Issue Book")
        self.r.geometry("1550x800+0+0")

        ltitle=Label(self.r,text="Books",bg="powder blue",fg="green",bd=10,relief=RIDGE,font=("times new roman",30,"bold"),padx=2,pady=6)
        ltitle.pack(side=TOP,fill=X)

        frame=Frame(self.r,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        frame.place(x=0,y=80,width=1355,height=400)

        #
        self.Member_Id_var=StringVar()
        self.FirstName_var=StringVar()
        self.LastName_var=StringVar()
        self.Address_var=StringVar()
        self.Pincode_var=StringVar()
        self.Mobile_No_var=StringVar()
        self.Book_Id_var=StringVar()
        self.Book_Title_var=StringVar()
        self.Author_Name_var=StringVar()
        self.Date_Borrowed_var=StringVar()
        self.Due_Date_var=StringVar()
        self.Book_Return_Day_var=StringVar()
        self.Late_Return_Fee_var=StringVar()
        self.Submission_Date_var=StringVar()
        self.Total_Cost_var=StringVar()

        #Data Frame Left

        DataFrameLeft=LabelFrame(frame,text="Member Information",bg="powder blue",fg="green",bd=10,relief=RIDGE,font=("times new roman",20,"bold"))
        DataFrameLeft.place(x=0,y=5,width=800,height=350)

        lblMemberId=Label(DataFrameLeft,font=("arial",12,"bold"),text="Member_Id",padx=2,pady=6,bg="powder blue")
        lblMemberId.grid(row=0,column=0,sticky=W)
        txtMemberId=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Member_Id_var,width=25)
        txtMemberId.grid(row=0,column=1)
        
        lblFirstName=Label(DataFrameLeft,font=("arial",12,"bold"),text="FirstName:",padx=2,pady=6,bg="powder blue")
        lblFirstName.grid(row=1,column=0,sticky=W)
        txtFirstName=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.FirstName_var,width=25)
        txtFirstName.grid(row=1,column=1)

        lblLastName=Label(DataFrameLeft,font=("arial",12,"bold"),text="LastName:",padx=2,pady=6,bg="powder blue")
        lblLastName.grid(row=2,column=0,sticky=W)
        txtLastName=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.LastName_var ,width=25)
        txtLastName.grid(row=2,column=1)

        lblAddress=Label(DataFrameLeft,font=("arial",12,"bold"),text="Address:",padx=2,pady=6,bg="powder blue")
        lblAddress.grid(row=3,column=0,sticky=W)
        txtAddress=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Address_var ,width=25)
        txtAddress.grid(row=3,column=1)

        lblPincode=Label(DataFrameLeft,font=("arial",12,"bold"),text="Pincode:",padx=2,pady=6,bg="powder blue")
        lblPincode.grid(row=4,column=0,sticky=W)
        txtPincode=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Pincode_var,width=25)
        txtPincode.grid(row=4,column=1)

        lblMobile_No=Label(DataFrameLeft,font=("arial",12,"bold"),text="Mobile_No:",padx=2,pady=6,bg="powder blue")
        lblMobile_No.grid(row=5,column=0,sticky=W)
        txtMobile_No=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Mobile_No_var ,width=25)
        txtMobile_No.grid(row=5,column=1)

        lblBookId=Label(DataFrameLeft,font=("arial",12,"bold"),text="BookId:",padx=2,pady=4,bg="powder blue")
        lblBookId.grid(row=0,column=2,sticky=W)
        txtBookId=Entry(DataFrameLeft,font=("arial",12,"bold"),width=25)
        txtBookId.grid(row=0,column=3)

        lblBook_Title=Label(DataFrameLeft,font=("arial",12,"bold"),text="Book_Title:",padx=2,pady=4,bg="powder blue")
        lblBook_Title.grid(row=1,column=2,sticky=W)
        txtBook_Title=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Book_Title_var ,width=25)
        txtBook_Title.grid(row=1,column=3)

        lblAuthor_Name=Label(DataFrameLeft,font=("arial",12,"bold"),text="Author_Name:",padx=2,pady=4,bg="powder blue")
        lblAuthor_Name.grid(row=2,column=2,sticky=W)
        txtAuthor_Name=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Author_Name_var ,width=25)
        txtAuthor_Name.grid(row=2,column=3)

        lblDate_Borrowed=Label(DataFrameLeft,font=("arial",12,"bold"),text="Date_Borrowed:",padx=2,pady=4,bg="powder blue")
        lblDate_Borrowed.grid(row=3,column=2,sticky=W)
        txtDate_Borrowed=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Date_Borrowed_var ,width=25)
        txtDate_Borrowed.grid(row=3,column=3)

        lblDate_Due=Label(DataFrameLeft,font=("arial",12,"bold"),text="Due_Date:",padx=2,pady=4,bg="powder blue")
        lblDate_Due.grid(row=4,column=2,sticky=W)
        txtDate_Due=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Due_Date_var ,width=25)
        txtDate_Due.grid(row=4,column=3)

        lblDays_Book_Available=Label(DataFrameLeft,font=("arial",12,"bold"),text="Book with Member:",padx=2,pady=4,bg="powder blue")
        lblDays_Book_Available.grid(row=5,column=2,sticky=W)
        txtDays_Book_Available=Entry(DataFrameLeft,font=("arial",12,"bold"),width=25)
        txtDays_Book_Available.grid(row=5,column=3)

        lblLate_Return_Fine=Label(DataFrameLeft,font=("arial",12,"bold"),text="Late Return Fine:",padx=2,pady=4,bg="powder blue")
        lblLate_Return_Fine.grid(row=6,column=2,sticky=W)
        txtLate_Return_Fine=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Late_Return_Fee_var ,width=25)
        txtLate_Return_Fine.grid(row=6,column=3)

        lblDate_Over_Due=Label(DataFrameLeft,font=("arial",12,"bold"),text="Submission Date:",padx=2,pady=4,bg="powder blue")
        lblDate_Over_Due.grid(row=7,column=2,sticky=W)
        txtDate_Over_Due=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Due_Date_var ,width=25)
        txtDate_Over_Due.grid(row=7,column=3)

        lblTotal_Cost=Label(DataFrameLeft,font=("arial",12,"bold"),text="Total Cost:",padx=2,pady=4,bg="powder blue")
        lblTotal_Cost.grid(row=8,column=2,sticky=W)
        txtTotal_Cost=Entry(DataFrameLeft,font=("arial",12,"bold"),textvariable=self.Total_Cost_var ,width=25)
        txtTotal_Cost.grid(row=8,column=3)



   


        DataFrameRight=LabelFrame(frame,text="Books Information",bg="powder blue",fg="green",bd=10,relief=RIDGE,font=("times new roman",20,"bold"))
        DataFrameRight.place(x=820,y=5,width=440,height=350)

        self.txtBox=Text(DataFrameRight,font=("times new roman",20,"bold"),width=12,height=9,padx=2,pady=6)
        self.txtBox.grid(row=0,column=2)

        
        listBoooks1=listBoooks.copy()

        

        listBox=Listbox(DataFrameRight,font=("times new roman",11,"bold"),width=25,height=18)
        listBox.grid(row=0,column=0,padx=4)

        listScrollBar=Scrollbar(DataFrameRight)
        listScrollBar.grid(row=0,column=1,sticky="ns")
        listScrollBar.config(command="listBox.yview")

        for itemsssss in listBoooks:
            listBox.insert(END,itemsssss)

        def SelectBook(event=""):
            value=str(listBox.get(listBox.curselection))
            x=value

        
       
        #----------Buttons------

        Framebutton=Frame(self.r,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        Framebutton.place(x=0,y=480,width=1350,height=70)

        btnAddData1=Button(Framebutton,text="Add Data",command=self.add_data(),font=("arial",12,"bold"),width=15,bg="sky blue",fg="white")
        btnAddData1.grid(row=0,column=1)

        btnAddData2=Button(Framebutton,text="Reset Data",font=("arial",12,"bold"),width=15,bg="sky blue",fg="white")
        btnAddData2.grid(row=0,column=2)

        btnAddData3=Button(Framebutton,text="Exit",font=("arial",12,"bold"),width=15,bg="sky blue",fg="white")
        btnAddData3.grid(row=0,column=3)

        btnAddData4=Button(Framebutton,text="Show Data",font=("arial",12,"bold"),width=23,bg="sky blue",fg="white")
        btnAddData4.grid(row=0,column=4)

        btnAddData5=Button(Framebutton,text="Update",font=("arial",12,"bold"),width=23,bg="sky blue",fg="white")
        btnAddData5.grid(row=0,column=5)

        btnAddData6=Button(Framebutton,text="Delete",font=("arial",12,"bold"),width=23,bg="sky blue",fg="white")
        btnAddData6.grid(row=0,column=6)

        


        #-----Info Frame
        FrameDetails=Frame(self.r,bd=12,relief=RIDGE,padx=20,bg="powder blue")
        FrameDetails.place(x=0, y=550, width=1460, height=170)


        
        TableFrame=Frame(FrameDetails,bd=6,relief=RIDGE,padx=20,bg="powder blue")
        TableFrame.place(x=0, y=0, width=1345, height=130)
        
        xscroll=ttk.Scrollbar(TableFrame,orient=HORIZONTAL)
        yscroll=ttk.Scrollbar(TableFrame,orient=VERTICAL)

        self.library_table =ttk.Treeview(TableFrame, column=("Member_Id","FirstName", "LastName","Address","Pincode","Mobile_No","Book_Id",
                                                             "Book_Title","Author_Name","Date_Borrowed","Due_Date","Book_Return_Days","Late_Return_Fee",
                                                             "Submission_Date","Total_Cost"),xscrollcommand=xscroll.set,yscrollcommand=yscroll.set)
        
        xscroll.pack(side=BOTTOM,fill=X)
        yscroll.pack(side=RIGHT,fill=Y)

        xscroll.config(command=self.library_table.xview)
        yscroll.config(command=self.library_table.yview)

        self.library_table.heading("Member_Id",text="Member Id")
        self.library_table.heading("FirstName",text="First Name")
        self.library_table.heading("LastName",text="Last Name")
        self.library_table.heading("Address",text="Address")
        self.library_table.heading("Pincode",text="Pincode")
        self.library_table.heading("Mobile_No",text="Mobile_No")
        self.library_table.heading("Book_Id",text="Book_Id")
        self.library_table.heading("Book_Title",text="Book_Title")
        self.library_table.heading("Author_Name",text="Author Name")
        self.library_table.heading("Date_Borrowed",text="Date_Borrowed")
        self.library_table.heading("Due_Date",text="Due_Date")
        self.library_table.heading("Book_Return_Days",text="Book_Return_Days")
        self.library_table.heading("Late_Return_Fee",text="Late Return_Fee")
        self.library_table.heading("Submission_Date",text="Submission_Date")
        self.library_table.heading("Total_Cost",text="Total_Cost")


        
        


        self.library_table["show"]="headings"
        self.library_table.pack(fill=BOTH,expand=1)

        self.library_table.column("Member_Id",width=100)
        self.library_table.column("FirstName",width=100)
        self.library_table.column("LastName",width=100)
        self.library_table.column("Address",width=100)
        self.library_table.column("Pincode",width=100)
        self.library_table.column("Mobile_No",width=100)
        self.library_table.column("Book_Id",width=100)
        self.library_table.column("Book_Title",width=100)
        self.library_table.column("Author_Name",width=100)
        self.library_table.column("Date_Borrowed",width=100)
        self.library_table.column("Due_Date",width=100)
        self.library_table.column("Book_Return_Days",width=100)
        self.library_table.column("Late_Return_Fee",width=100)
        self.library_table.column("Submission_Date",width=100)
        self.library_table.column("Total_Cost",width=100)

        def add_data(self):
            mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Rishuk21",
            database="li"
            )

            cur=mydb.cursor()
            cur.execute("insert into library values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,)",(
                self.Member_Id_var,self.FirstName_var,self.LastName_var,self.Address_var,self.Pincode_var,self.Mobile_No_var
                ,self.Book_Id_var,self.Book_Title_var,self.Author_Name_var,self.Date_Borrowed_var,self.Due_Date_var
                ,self.Book_Return_Day_var,self.Late_Return_Fee_var,self.Submission_Date_var,self.Total_Cost_var
            
            ))
            cur.commit()
            cur.close()
            messagebox.showinfo("result","Data Entered Successfully")






        





        
if __name__=="__main__":
    r=Tk()
    obj=booksss(r)
    r.mainloop()
