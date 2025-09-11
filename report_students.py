import tkinter as tk
import os
from datetime import  datetime
import openpyxl
from openpyxl import Workbook,load_workbook
from tkinter import messagebox


def genrate_report():
    try:
        wb_student=load_workbook("students.xlsx")
        ws_student=wb_student.active
    except:
        messagebox.showwarning("Error","students file is not found")
        return

    try:
        wb_attendance=load_workbook("attendance.xlsx")
        ws_attendance=wb_attendance.active
    except:
        messagebox.showwarning("Error","attendance file is not found ")
        return

    students_name=[]
    for row in ws_student.iter_rows(min_row=2,values_only=True):
        students_name.append(row[0])

    today=datetime.now().strftime("%Y-%m-%d")
    persent_names=[]
    for row in ws_attendance.iter_rows(min_row=2,values_only=True):
        name,date,_=row
        if date==today:
            persent_names.append(name)

    absent_names=[name for name in students_name if name not in persent_names]

    total_stusents=len(students_name)
    total_persnets=len(persent_names)
    total_absent=len(absent_names)

    reprt_window=tk.Toplevel()
    reprt_window.title("report")
    reprt_window.geometry("700x600")
    tk.Label(reprt_window,text=f"total students= {total_stusents}",font=("Arial",16)).pack(pady=5)
    tk.Label(reprt_window,text=f" total persent= {total_persnets}",font=("Arial",16)).pack(pady=5)
    tk.Label(reprt_window,text=f" total absent= {total_absent}",font=("Arial",16)).pack(pady=5)

    tk.Label(reprt_window,text="name persnet",font=("Arial",16)).pack(pady=10)
    present_listbox=tk.Listbox(reprt_window,width=40,height=8)
    present_listbox.pack()
    for name in persent_names:
        present_listbox.insert(tk.END,name)

    tk.Label(reprt_window,text="name of absent",font=("Arial",16)).pack(pady=10)
    absent_name_last=tk.Listbox(reprt_window,width=40,height=8)
    absent_name_last.pack()
    for name in absent_names:
        absent_name_last.insert(tk.END,name)



    def save_rep():
        report_file=f" report_{today}.xlsx"
        wb_report=Workbook()
        ws=wb_report.active
        ws.title="Attendance report"

        ws.append(["date",today])
        ws.append(["total st",total_stusents])
        ws.append(["total pres",total_persnets])
        ws.append(["total abs",total_absent])
        ws.append([])

        ws.append(["name present"])
        for name in persent_names:
            ws.append([name])

        ws.append([])
        ws.append(["name of abs"])
        for name in absent_names:
            ws.append([name])
        wb_report.save(report_file)
        messagebox.showinfo("done","done save file")
    tk.Button(reprt_window,text="save report",font=("Arial",16),command=save_rep).pack(pady=15)
root=tk.Tk()
root.title("report")
root.geometry("500x400")
tk.Button(root,text="generate report",font=("Arial",16),command=genrate_report).pack(pady=50)
root.mainloop()

