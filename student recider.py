import tkinter as tk
from tkinter import messagebox

root=tk.Tk()
root.title("welcome..")
root.geometry("800x600")






def open_reg_student():
    messagebox.showinfo("here record info","regi student")

def open_attedance_window():
    messagebox.showinfo("here attenance ","window attendance ")

def export_report():
    messagebox.showinfo("done report","window report")


title_label=tk.Label(root,text="recoder system",font=("Arial",16,"bold"))
title_label.pack(pady=5)

reg_button=tk.Button(root,text="info recoder student",font=("Arial",16),width=30,command=open_reg_student)
reg_button.place(x=200,y=200)

att_button=tk.Button(root,text="attentance student",font=("Arial",16),width=30,command=open_attedance_window)
att_button.place(x=200,y=300)

exp_rep_button=tk.Button(root,text="export report",font=("Arial",16),width=30,command=export_report)
exp_rep_button.place(x=200,y=400)

root.mainloop()