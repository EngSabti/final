import tkinter as tk
from tkinter import messagebox,ttk
import  random
import openpyxl
import  string
import os
from openpyxl import Workbook,load_workbook


def generate_auto_id(file_path):
    if not os.path.exists(file_path):
        return "001"
    wb=load_workbook(file_path)
    ws=wb.active
    row_count=ws.max_row
    if row_count <2:
        return "001"
    last_id=ws.cell(row=row_count,column=2).value
    if last_id and last_id.isdigit():
        id=str(int(last_id)+1).zfill(3)
        print("s_id=",id)
        return id
    return "001"






def generate_pass():
    return ''.join(random.choices(string.ascii_letters+string.digits,k=4))

def save_student():
    global file_path
    file_path = "students.xlsx"
    name=entry_name.get()
    stentent_id=generate_auto_id(file_path)
    department=dept_val.get()
    pass_name=generate_pass()
    if not name or not stentent_id:
        messagebox.showwarning("يرجى ادخال الصحيح","error")
        return



    if not os.path.exists(file_path):
        wb=Workbook()
        ws=wb.active
        ws.append(["name","id_name","dept","pass_num"])
    else:
        wb=openpyxl.load_workbook(file_path)
        ws=wb.active

    ws.append([name,stentent_id,department,pass_name])
    wb.save(file_path)
    messagebox.showinfo("done saved",f"pass={pass_name} \n ID={stentent_id}")
    entry_name.delete(0,tk.END)




root=tk.Tk()
root.title("welcome")
root.geometry("800x600")

tk.Label(root,text="name: ",font=("Arial",16)).place(x=20,y=20)
entry_name=tk.Entry(root,font=("Arial",16))
entry_name.place(x=120,y=30)
#
# tk.Label(root,text="ID st=",font=("Arial",16)).place(x=20,y=70)
# entry_id=tk.Entry(root,font=("Arial",16))
# entry_id.place(x=120,y=70)

tk.Label(root,text="dept=",font=("Arial",16)).place(x=20,y=110)
dept_val=tk.StringVar()
dept_men=ttk.Combobox(root,textvariable=dept_val,font=("Arial",16),state="readonly")
dept_men['values']=["ENG","LAW","MEDIA"]
dept_men.place(x=120,y=110)


save_but=tk.Button(root,text="saved st",font=("Arial",16),bg="green",fg="white",command=save_student)
save_but.place(x=140,y=160)



root.mainloop()












    
