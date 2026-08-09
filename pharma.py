from tkinter import *
import PIL
from PIL import Image, ImageTk
import random
from tkinter import ttk, messagebox
import csv
from csv import DictWriter,DictReader
from random import randint, randrange
from datetime import datetime
from tkcalendar import DateEntry
import operator
try:
    import Tkinter as tk
except:
    import tkinter as tk



        
class Pharmacy:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry("1500x1200+0+0")
        self.root.resizable(False, False)
        #self.root.iconbitmap(r"C:\Users\JYOTHI ROHIT LALITHA\OneDrive\Desktop\Pharmacy-Management-System-Project-in-Python-Source-Code\Pharmacy_management-system-master\image\2.png")

        ##### ADDMED VARIABLE ######
        self.ref_variable = StringVar()
        self.addmed_variable = StringVar()

        ########## MEDICINE DEPARTMENT VARIABLE #######
        self.refno_var = StringVar()
        self.companyname_var = StringVar()
        self.typemed_var = StringVar()
        self.medicine_var = StringVar()
        self.lotno_var = StringVar()
        self.issuedt_var = StringVar()
        self.expdt_var = StringVar()
        self.uses_var = StringVar()
        self.sideeffect_var = StringVar()
        self.warning_var = StringVar()
        self.dosage_var = StringVar()
        self.price_var = StringVar()
        self.quantity_var = StringVar()

        self.search_by = StringVar()
        self.search_txt = StringVar()

        ######## title animation #########
        self.txt = "PHARMACY MANAGEMENT SYSTEM"
        self.count = 0
        self.text = ""
        self.color = ["green"]
        self.heading = Label(self.root, text=self.txt, font=(
            "times new roman", 30, "bold"), bg='PINK', fg="blue", bd=9, relief=RIDGE)
        self.heading.pack(side=TOP, fill=X)
        self.slider()
        self.heading_color()

        # lbltitle=Label(self.root,text=" PHARMACY MANAGEMENT SYSTEM",bd=11,relief=RIDGE
                            # ,bg='#7FFFD4',fg='#0020C2',font=('times new roman',35,'bold'),padx=2,pady=4)
        # lbltitle.pack(side=TOP,fill=X)

        ######### pharmacy logo label #######
        img1 = Image.open(r"C:\Users\JYOTHI ROHIT LALITHA\OneDrive\Desktop\Pharmacy-Management-System-Project-in-Python-Source-Code\Pharmacy_management-system-master\image\2.png")
        img1 = img1.resize((70, 45), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)
        b1 = Button(self.root, image=self.photoimg1,
                    borderwidth=0, bg='YELLOW')
        b1.place(x=15, y=8)

        ###### Top Frame #####
        topframe = Frame(self.root, bg='LAVENDER', bd=10, relief=RIDGE, padx=20)
        topframe.place(x=0, y=62, width=1500, height=700)

        ########  down button frame #######
        #down_buttonframe = Frame(
         #   self.root, bg='LAVENDER', bd=10, relief=RIDGE, padx=20)
        #down_buttonframe.place(x=30, y=490, width=700, height=50)

            

        ######## left small frame #######
        left_smallframe = LabelFrame(topframe, bg='LAVENDER', bd=10, relief=RIDGE,
                                     padx=20, text="Medicine Information", font=("arial", 13, "bold"), fg="BLACK")
        left_smallframe.place(x=0, y=5, width=1440, height=300)

           #### labeling & entry box #########

        # 1

        ref_label = Label(left_smallframe, text="Reference No. :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        ref_label.grid(row=0, column=0)

        

        self.ref_combo = Entry(left_smallframe, textvariable=self.refno_var, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.ref_combo.grid(row=0, column=1)
        #self.ref_combo.current(0)

        # 2

        company_label = Label(left_smallframe, text="Company Name  :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        company_label.grid(row=2, column=0)

        self.company_entry = Entry(left_smallframe, textvariable=self.companyname_var, width=24, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.company_entry.grid(row=2, column=1)

        # 3
        type_label = Label(left_smallframe, text="Type Of Medicine :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        type_label.grid(row=15, column=0, sticky=W)

        self.type_combo = ttk.Combobox(left_smallframe, textvariable=self.typemed_var, width=22, font=(
            "times new roman", 13, "bold"), state="readonly")
        self.type_combo["values"] = (
            " Select  ", "Tablet", "Capsule", "Injection", "Syrup", "Drops", "Inhales")
        self.type_combo.grid(row=15, column=1)
        self.type_combo.current(0)

        # 4

        medname_label = Label(left_smallframe, text="Medicine Name :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        medname_label.grid(row=20, column=0, sticky=W)

        

        self.medname_combo = Entry(left_smallframe, textvariable=self.medicine_var, width=24, font=(
            "times new roman", 13, "bold"),fg="black", bg="white" )
        #self.medname_combo["values"] = ('Select',row_02)
        self.medname_combo.grid(row=20, column=1)
        #self.medname_combo.current(0)

        # 5

        lot_label = Label(left_smallframe, text=" Lot No. :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        lot_label.grid(row=0, column=2)

        self.lot_entry = Entry(left_smallframe, textvariable=self.lotno_var, width=24, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.lot_entry.grid(row=0, column=3)

        # 6

        issue_label = Label(left_smallframe, text=" Issue Date :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        issue_label.grid(row=2, column=2)

        self.issue_entry =DateEntry(left_smallframe, textvariable=self.issuedt_var, width=22, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.issue_entry.grid(row=2, column=3)

        # 7

        exp_label = Label(left_smallframe, text=" Expiry Date :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        exp_label.grid(row=15, column=2)

        self.exp_entry = DateEntry(left_smallframe, textvariable=self.expdt_var, width=22, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.exp_entry.grid(row=15, column=3)

        # 8

        use_label = Label(left_smallframe, text=" Uses :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        use_label.grid(row=20, column=2)

        self.use_entry = Entry(left_smallframe, textvariable=self.uses_var, width=24, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.use_entry.grid(row=20, column=3)

        # 9

        sideeffect_label = Label(left_smallframe, text=" Side Effect :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        sideeffect_label.grid(row=0, column=4)

        self.sideeffect_entry = Entry(left_smallframe, textvariable=self.sideeffect_var, width=28, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.sideeffect_entry.grid(row=0, column=5)

        

        # 10

        dosage_label = Label(left_smallframe, text=" Dosage :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        dosage_label.grid(row=2, column=4)

        self.dosage_entry = Entry(left_smallframe, textvariable=self.dosage_var, width=28, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.dosage_entry.grid(row=2, column=5)

        # 12

        price_label = Label(left_smallframe, text=" Tablet Price :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        price_label.grid(row=15, column=4)

        self.price_entry = Entry(left_smallframe, textvariable=self.price_var, width=28, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.price_entry.grid(row=15, column=5)

        # 13

        qt_label = Label(left_smallframe, text=" Tablet Quantity :", padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        qt_label.grid(row=20, column=4)

        self.qt_entry = Entry(left_smallframe, textvariable=self.quantity_var, width=28, font=(
            "times new roman", 13, "bold"), fg="black", bg="white")
        self.qt_entry.grid(row=20, column=5)


        

            ######## image in left small frame #####
        # image 1
        self.bg = ImageTk.PhotoImage(file=r"C:\Users\JYOTHI ROHIT LALITHA\OneDrive\Desktop\Pharmacy-Management-System-Project-in-Python-Source-Code\Pharmacy_management-system-master\image\med.jpg")
        lbl_bg = Label(left_smallframe, image=self.bg)
        lbl_bg.place(x=1165, y=20, width=200, height=150)
        

        # save life label
        save_bgg = Label(left_smallframe, text="----------- Stay Home Stay Safe -----------",
                         font=("arial", 13, "bold"), bg='PINK', fg="white")
        save_bgg.place(x=900, y=180, width=400)

        ###### all buttons ######
        add_button = Button(left_smallframe, text="Add Medicine", command=self.addmedicine, font=(
            "arial", 12, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="YELLOW")
        add_button.grid(row=22, column=0)

        update_button = Button(left_smallframe, command=self.update_new, text="Update", font=(
            "arial", 13, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="white")
        update_button.grid(row=22, column=1)

        delete_button = Button(left_smallframe, text="Delete", command=self.delete_row, font=("arial", 13, "bold"), width=13,
                               fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="black", activeforeground="white")
        delete_button.grid(row=22, column=2)

        reset_button = Button(left_smallframe, text="Reset", command=self.clear_new, font=("arial", 13, "bold"), width=12,
                              fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="black", activeforeground="white")
        reset_button.grid(row=22, column=3)
        
        exit_button = Button(left_smallframe, command=root.destroy, text="Exit", font=(
          "arial", 13, "bold"), width=11, fg="RED", bg="WHITE", bd=3, relief=RIDGE, activebackground="black", activeforeground="white")
        exit_button.grid(row=22, column=4)

    
        
        #self.fetch_datamed()
        ######### down frame #######
        down_frame = Frame(self.root, bg='BLACK', bd=10, relief=RIDGE)
        down_frame.place(x=30, y=422, width=1430, height=300)

        ########## scrollbar in down frame ########
        scroll_frame = Frame(down_frame, bd=2, relief=RIDGE, bg="white")
        scroll_frame.place(x=0, y=0, width=1405, height=280)

        ##### scrollbar code #####
        scroll_x = ttk.Scrollbar(scroll_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(scroll_frame, orient=VERTICAL)
        self.info_table = ttk.Treeview(scroll_frame, column=("ref no", "comp name", "type", "medi name", "lot no", "issue", "exp",
                                     "uses", "side effect", "dosage", "price", "product"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.info_table.xview)
        scroll_y.config(command=self.info_table.yview)

        self.info_table.heading("ref no", text="Ref No.")
        self.info_table.heading("comp name", text="Company Name")
        self.info_table.heading("type", text="Type Of Medicine")
        self.info_table.heading("medi name", text="Medicine Name")
        self.info_table.heading("lot no", text="Lot No.")
        self.info_table.heading("issue", text="Issue Date")
        self.info_table.heading("exp", text="Expiry Date")
        self.info_table.heading("uses", text="Uses")
        self.info_table.heading("side effect", text="Side Effects")
        self.info_table.heading("dosage", text="Dosage")
        self.info_table.heading("price", text="Medicine Price")
        self.info_table.heading("product", text="Product Qt.")

        self.info_table["show"] = "headings"
        self.info_table.pack(fill=BOTH, expand=1)

        self.info_table.column("ref no", width=100)
        self.info_table.column("comp name", width=100)
        self.info_table.column("type", width=100)
        self.info_table.column("medi name", width=100)
        self.info_table.column("lot no", width=100)
        self.info_table.column("issue", width=100)
        self.info_table.column("exp", width=100)
        self.info_table.column("uses", width=100)
        self.info_table.column("side effect", width=100)
        self.info_table.column("dosage", width=100)
        self.info_table.column("price", width=100)
        self.info_table.column("product", width=100)

        self.info_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_new()

  
        
    def get_cursor(self,event=""):
            cursor_row=self.info_table.focus()
            content=self.info_table.item(cursor_row)
            row=content["values"]
            self.refno_var.set(row[0])
            self.companyname_var.set(row[1])
            self.typemed_var.set(row[2])
            self.medicine_var.set(row[3])
            self.lotno_var.set(row[4])
            self.issuedt_var.set(row[5])
            self.expdt_var.set(row[6])
            self.uses_var.set(row[7])
            self.sideeffect_var.set(row[8])
            self.dosage_var.set(row[9])
            self.price_var.set(row[10])
            self.quantity_var.set(row[11])
  
   
             
    ######## MEDICINE DEPARTMENT FUNCTIONALITY #######
    
    
    def addmedicine(self):
        if self.refno_var.get() == "" or self.lotno_var.get() == "" or self.typemed_var.get() == "":
            messagebox.showerror("Error","All fields are required")
        else:
            #med_list=[]
            med_list1=[self.ref_combo.get(),self.company_entry.get(),self.type_combo.get(),self.medname_combo.get(),self.lot_entry.get(),
                      self.issue_entry.get(),self.exp_entry.get(),self.use_entry.get(),self.sideeffect_entry.get(),self.dosage_entry.get(),
                      self.price_entry.get(),self.qt_entry.get()]
            med_list1.append(med_list1)
            #print(med_list)
            with open("../Documents/med_name.csv","a",newline="") as file:
            


                coloumn_names = ["Ref No.","Company Name","Type Of Medicine","Medicine Nmae","Lot No.","Issue Date","Expiry Date","Uses","Side Effects","Dosages","Medicine Price","Product Qt."]
                dict = {"Ref No.":self.ref_combo.get() , "Company Name":self.company_entry.get(), "Type Of Medicine":self.type_combo.get(), "Medicine Nmae":self.medname_combo.get(),"Lot No.":self.lot_entry.get(),"Issue Date":self.issue_entry.get(),
                          "Expiry Date":self.exp_entry.get(),"Uses":self.use_entry.get(),"Side Effects":self.sideeffect_entry.get(), "Dosages":self.dosage_entry.get(),
                    
                      "Medicine Price":self.price_entry.get(),"Product Qt.": self.qt_entry.get() }
                data = DictWriter(file, fieldnames= coloumn_names)
                data.writerow(dict)
                file.close()
                messagebox.showinfo("Success", "MEDICINE ADDED")
               
                self.fetch_new()
               

    def fetch_new(self):
        rows=0
        
        
        self.info_table.delete(*self.info_table.get_children())
        with open('../Documents/med_name.csv') as csv_file:
            csv_reader = csv.reader(csv_file)
            rows = list(csv_reader)
            rows.pop(0)
            for i in rows:
                #print(i)
                self.info_table.insert("", END, values=i)
        
    
    

    def update_new(self):
        
        if self.refno_var.get() == "" or self.lotno_var.get() == "" or self.typemed_var.get() == "":
            messagebox.showerror("Error","All fields are required")
        else:
            #add csv file
            #print(self.ref_combo.get())
            i=0
            j=0
            with open('../Documents/med_name.csv') as csv_file:
                csv_reader = csv.reader(csv_file)
                rows = list(csv_reader)
                f=0
                Ref_No = self.ref_combo.get()
                nrec=[]
                for rec in rows:
                   
                    if rec[0] == Ref_No:
                        rec[1]=self.company_entry.get()
                        rec[2]=self.type_combo.get()
                        rec[3]=self.medname_combo.get()
                        rec[4]=self.lot_entry.get()
                        rec[5]=self.issue_entry.get()
                        rec[6]=self.exp_entry.get()
                        rec[7]=self.use_entry.get()
                        rec[8]=self.sideeffect_entry.get()
                        rec[9]=self.dosage_entry.get()
                        rec[10]=self.price_entry.get()
                        rec[11]=self.qt_entry.get()
                      
                        #print(rec)
                        f=1
                    nrec.append(rec)
                if f>0:
                    with open("../Documents/med_name.csv","w",newline="") as file:
                        messagebox.showinfo("Success","Successfully updated")
                        w=csv.writer(file)
                        w.writerows(nrec)
                       # print(nrec)
                        file.close()
                        self.fetch_new()


    
    def updatefile(self,updatedlist):
        with open("../Documents/med_name.csv","w",newline="") as f:
            Writer=csv.writer(f)
            Writer.writerows(updatedlist)
            messagebox.showinfo("Success", "MEDICINE DELETED")

    def delete_row(self):
        updatedlist=[]
        with open("../Documents/med_name.csv",newline="") as f:
          reader=csv.reader(f)
          username=self.ref_combo.get()
          for row in reader: 
            
                if row[0]!=username: 
                    updatedlist.append(row) 
         
          self.updatefile(updatedlist)
          self.fetch_new()
          self.clear_new()


        
    def clear_new(self):
        self.refno_var.set("")
        self.companyname_var.set("")
        self.typemed_var.set("")
        self.medicine_var.set("")
        self.lotno_var.set("")
        self.issuedt_var.set("")
        self.expdt_var.set("")
        self.uses_var.set("")
        self.sideeffect_var.set("")
        self.warning_var.set("")
        self.dosage_var.set("")
        self.price_var.set("")
        self.quantity_var.set("")
      

    def slider(self):
        if self.count>=len(self.txt):
            self.count=-1
            self.text=""
            self.heading.config(text=self.text)
        else:
            self.text=self.text+self.txt[self.count]
            self.heading.config(text=self.text)
        self.count+=1
        self.heading.after(200,self.slider)
    def heading_color(self):
        fg=random.choice(self.color)
        self.heading.config(fg=fg)
        self.heading.after(100,self.heading_color)
    


class Bill_Window:
    
    
    def __init__(self, root):

        self.l=[]
        med_name=[]
        self.newWindow = Toplevel(root)
        self.newWindow.title("Bill Window")
        self.newWindow.geometry("1500x1200+0+0")
        self.newWindow.resizable(False, False)
        self.text = Text(self.newWindow)  
        self.newWindow.configure(bg='lavender')  
              
        self.text.place(x=760,y=100,height=550, width=700)
        self.Bill_no=randrange(10000, 99999)
        self.Bill_no="B"+(str(self.Bill_no))
        self.now = datetime.now()
        self.dt_time = self.now.strftime("%d/%m/%Y %H:%M")
        self.Cust_no=randrange(1000, 9999)
        self.Cust_no="C"+(str(self.Cust_no))
              
       
        
        canvas=Canvas(self.newWindow)
        
       
        var= StringVar()

        self.refno_var = StringVar()
        self.medicine_var = StringVar()
        self.price_var = StringVar()
        self.qt_var = StringVar()
        self.total_var = StringVar()
        self.customer_name =  StringVar()
        self.customer_ph = StringVar()
        
       
        ref_label = Label(self.newWindow,text="Reference No. :",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        ref_label.place(x=4, y=340)

        self.ref_combo = Entry(self.newWindow,  textvariable=self.refno_var, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.ref_combo.place(x=150, y=345)

        
        
           
        med_name= Label(self.newWindow, text="Medicine Name :",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        med_name.place(x=4, y=400)
        
        self.med_name = Entry(self.newWindow, textvariable= self.medicine_var, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        self.med_name.place(x=150, y=400)


        med_price= Label(self.newWindow, text="Medicine Price :",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        med_price.place(x=4, y=460)

        self.med_price = Entry(self.newWindow, textvariable=self.price_var,  width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.med_price.place(x=150, y=460)

        
        down_frame = Frame(self.newWindow, bg='BLACK', bd=10, relief=RIDGE)
        down_frame.place(x=20, y=30, width=500, height=280)

        ########## scrollbar in down frame ########
        scroll_frame = Frame(down_frame, bd=2, relief=RIDGE, bg="white")
        scroll_frame.place(x=0, y=0, width=470, height=260)

        ##### scrollbar code #####
        scroll_x = ttk.Scrollbar(scroll_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(scroll_frame, orient=VERTICAL)
        self.info_table = ttk.Treeview(scroll_frame, column=("ref no",  "medi name","price"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.info_table.xview)
        scroll_y.config(command=self.info_table.yview)

        self.info_table.heading("ref no", text="Ref No.")
        
        self.info_table.heading("medi name", text="Medicine Name")
       
        self.info_table.heading("price", text="Medicine Price")
        
        self.info_table["show"] = "headings"
        self.info_table.pack(fill=BOTH, expand=1)

        self.info_table.column("ref no", width=100)
        self.info_table.column("medi name", width=100)
        self.info_table.column("price", width=100)
       

        self.info_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_new()
        

        total_button = Button(self.newWindow, command=self.total, text="TOTAL", font=(
            "arial", 12, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="YELLOW")
        total_button.place(x=450, y=345)


        reset_button = Button(self.newWindow, text="RESET", command=self.clear_new, font=(
            "arial", 12, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="YELLOW")
        reset_button.place(x=450, y=400)


        add_button = Button(self.newWindow,command=self.add_to_bill, text="ADD TO BILL", font=(
            "arial", 12, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="YELLOW")
        add_button.place(x=450, y=450)

        exit_button = Button(self.newWindow, command=root.destroy, text="Exit", font=(
          "arial", 13, "bold"), width=11, fg="RED", bg="WHITE", bd=3, relief=RIDGE, activebackground="black", activeforeground="white")
        exit_button.place(x=1300,y=700)

        generate_button = Button(self.newWindow,command=self.generate_Bill, text="GENERATE BILL", font=(
            "arial", 12, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="YELLOW")
        generate_button.place(x=800, y=700)

        clear_button = Button(self.newWindow,command=self.clear_textbox, text="CLEAR", font=(
            "arial", 12, "bold"), width=14, fg="GREEN", bg="WHITE", bd=3, relief=RIDGE, activebackground="GREEN", activeforeground="YELLOW")
        clear_button.place(x=1050, y=700)


        #canvas.create_line(1,25,800,25,width=5)
        #canvas.pack()


        med_qt= Label(self.newWindow, text="Medicine Quantity:",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        med_qt.place(x=4, y=510)

        self.med_qt = Entry(self.newWindow, textvariable=self.qt_var, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.med_qt.place(x=150, y=510)

        
        total_cost = Label(self.newWindow,text="Total Cost:",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        total_cost.place(x=4, y=600)

        self.total_cost = Entry(self.newWindow, textvariable=self.total_var, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.total_cost.place(x=150, y=600)
        

        customer_name = Label(self.newWindow,  text="Customer Name:",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        customer_name.place(x=4, y=650)

        self.customer_name = Entry(self.newWindow,textvariable=self.customer_name, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.customer_name.place(x=150, y=650)


        customer_ph = Label(self.newWindow, text="Customer Ph_No.:",  padx=2, pady=4, font=(
            "times new roman", 13, "bold"), bg="LAVENDER")
        customer_ph .place(x=4, y=700)

        self.customer_ph  = Entry(self.newWindow, textvariable=self.customer_ph, width=24, font=(
            "times new roman", 13, "bold"), fg='black',bg='white')
        
        self.customer_ph .place(x=150, y=700)
        self.welcome()

    def get_cursor(self,event=""):
            cursor_row=self.info_table.focus()
            content=self.info_table.item(cursor_row)
            row=content["values"]
            #print(row)
            self.refno_var.set(row[0])
            self.medicine_var.set(row[1])
            self.price_var.set(row[2])


    def fetch_new(self):
        rows=0
       
        
        self.info_table.delete(*self.info_table.get_children())
        with open('../Documents/med_name.csv') as csv_file:
            csv_reader = csv.reader(csv_file)
            rows = list(csv_reader)
            rows.pop(0)          
            for i in rows:
                ref_no = i[0]
                medicine_name = i[3]
                medicine_price = i[10]
                self.info_table.insert("", END, values=(ref_no, medicine_name, medicine_price))


    def clear_new(self):
        self.refno_var.set("")
        self.medicine_var.set("")
        self.price_var.set("")
        self.qt_var.set("")
        
        


    def total(self):
        var1=int(self.price_var.get())
        var2=int(self.qt_var.get())
        total = var1*var2
        self.l.append(int(total))
        self.total_var.set("Rs. "+str(total))

    def welcome(self):
            
            self.text.delete(1.0,END)
            self.text.insert(END,f" Bill No. : {self.Bill_no}  \n")
            self.text.insert(END,f" Date : {self.dt_time} \n")
            self.text.insert(END,f" Customer No. : {self.Cust_no}\n ")
            self.text.insert(END,f"Name : {self.customer_name.get()} \n")
            self.text.insert(END,f" Phone No. :  {self.customer_ph.get() }\n\n")
            self.text.insert(END,f" =====================================================================================\n")
            self.text.insert(END,f"\t Ref_No.\t\tMedcine Name\t\t\tQuantity\t\t\tPrice\n")
            self.text.insert(END,f" =====================================================================================\n")

    def add_to_bill(self):
        self.text.insert((10.0+float(len(self.l)-1)),f"\t{ self.refno_var.get()}\t\t{self.medicine_var.get()}\t\t\t {self.qt_var.get()}\t\t\t{self.total_var.get()}\n")
        
        
    def generate_Bill(self):
        if self.customer_name.get()=="" or self.customer_ph.get()=="":
             messagebox.showerror("Error","Customer details are required", parent=self.newWindow)

        else:
            text=self.text.get(10.0,(10.0+float(len(self.l))))
            self.welcome() 
            self.text.insert(END,text) 

            self.text.insert(END,f" =====================================================================================\n")
            self.text.insert(END,f" \t\t\t\t\t\t\t Total amt : \t  Rs. {sum(self.l) }\n\n")
            

    def clear_textbox(self):
        
       self.text.delete("1.0","end")
       self.welcome()
        
    
class Window1:
     def __init__(self, root):
       
        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry('1500x1200+0+0')
        self.root.resizable(False, False)
        self.txt = "PHARMACY MANAGEMENT SYSTEM"
        self.count = 0
        self.text = ""
        self.color = ["green"]
        self.heading = Label(self.root, text=self.txt, font=(
            "times new roman", 30, "bold"), bg='PINK', fg="blue", bd=9, relief=RIDGE)
        self.heading.pack(side=TOP, fill=X)
        #self.slider()
        #self.heading_color()


        #label1 = Label(self.root,text="PHARMA STORE\n", font=("times new roman", 45, "bold"),bg='white', fg="blue")
        #label1.pack()
        
        frame1 = LabelFrame(self.root, bg="lavender", padx=150, pady=50, bd=3, relief="solid")
        frame1.pack(pady=70)
        
        bt1 = Button(frame1, text="Admin login", padx=20, pady=5, font=("times new roman", 35, "bold"),bg='white', fg="blue", command=self.somefunction)
        bt1.pack(pady=50)
        
        bt2 = Button(frame1, text="Med and Billing", padx=20, pady=5, font=("times new roman", 35, "bold"),bg='white', fg="blue", command=self.onefunction)
        bt2.pack(pady=50)
                
     def somefunction(self):
        root.quit()
        obj=Pharmacy(root)


     def onefunction(self):
        root.quit()
        obj1=Bill_Window(root)
        
   


if __name__ == '__main__':

    root=Tk()
    window = Window1(root)
   
    #obj=Pharmacy(root)
    root.mainloop()
