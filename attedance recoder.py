import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from openpyxl import Workbook,load_workbook


def mark_attendance():
    pass_input=pass_entry.get()
    if not pass_input:
        messagebox.showwarning("entry pass !!","Error")
        return

    student_file="students.xlsx"
    if not os.path.exists(student_file):
        messagebox.showwarning("file not found","Error")
        return

    wb=load_workbook(student_file)
    ws=wb.active


    found=False
    student_name=""
    for row in ws.iter_rows(min_row=2,values_only=True):
        name,id_name,dept,pass_num=row
        print(pass_num)
        if pass_input==pass_num:
            found=True
            student_name=name
            break

    if not found:
        messagebox.showwarning("error pass","Error")
        return

    now=datetime.now()
    date_string=now.strftime("%Y-%m-%d")
    time_str=now.strftime("%H-%M-%S")

    attendance_file="attendance.xlsx"

    if not os.path.exists(attendance_file):
        wb_att=Workbook()
        ws_att=wb_att.active
        ws_att.append(["Name","Date","Time"])
    else:
       wb_att=load_workbook(attendance_file)
       ws_att=wb_att.active

    ws_att.append([name,date_string,time_str])
    wb_att.save(attendance_file)
    messagebox.showinfo("ok  attendance done","good")
    pass_entry.delete(0,tk.END)

root=tk.Tk()
root.title("attendance students")
root.geometry("400x300")


tk.Label(root,text="entry pass ",font=("Arial",16)).pack(pady=20)
pass_entry=tk.Entry(root,font=("Arial",16))
pass_entry.pack()
mark_btu=tk.Button(root,text="recoder",font=("Arial",16),command=mark_attendance)
mark_btu.pack(pady=30)

root.mainloop()





