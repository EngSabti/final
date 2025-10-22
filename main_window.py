import  tkinter as tk
from tkinter import ttk
window_width = 1000
window_height = 480

root = tk.Tk()
# root.geometry("800x400")
root.title("Main Window")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_position = int((screen_width / 2) - (window_width / 2))
y_position = int((screen_height / 2) - (window_height / 2))


root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")





bt1_pre=tk.Button(root,text="Show presuree sensors",font=("Arial",16,"bold"),relief="ridge",borderwidth=3)
bt1_pre.place(x=50,y=200)


bt2_temp=tk.Button(root,text="Show Temp sensors",font=("Arial",16,"bold"),relief="ridge",borderwidth=3)
bt2_temp.place(x=350,y=200)


bt3_pzem=tk.Button(root,text="Show Ac_Meter sensor",font=("Arial",16,"bold"),relief="ridge",borderwidth=3)
bt3_pzem.place(x=650,y=200)

bt4_data=tk.Button(root,text="All data sensors",font=("Arial",16,"bold"),relief="ridge",borderwidth=3)
bt4_data.place(x=370,y=300)








tk.Label(root, text="Welcome to  system Monitor ",font=("Arial",18)).pack(pady=10)

root.mainloop()