import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

CSV_FILE = "incidents.csv"

# Load CSV
try:
    df = pd.read_csv(CSV_FILE)
except:
    df = pd.DataFrame(columns=["ID","Incident Type","Location","Status","Response Time (min)","Reported At"])
    df.to_csv(CSV_FILE,index=False)

# GUI
root = tk.Tk()
root.title("Emergency360 Demo")
root.geometry("800x500")

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    for i,row in df.iterrows():
        tree.insert("", "end", values=list(row))

def add_incident():
    global df
    new_id = df["ID"].max() + 1 if not df.empty else 1
    itype = type_var.get()
    loc = location_var.get()
    status = status_var.get()
    response = response_var.get()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    if itype=="" or loc=="" or status=="" or response=="":
        messagebox.showwarning("Input Error","Fill all fields")
        return
    df = pd.concat([df, pd.DataFrame([{
        "ID": new_id,
        "Incident Type": itype,
        "Location": loc,
        "Status": status,
        "Response Time (min)": int(response),
        "Reported At": now
    }])], ignore_index=True)
    df.to_csv(CSV_FILE,index=False)
    refresh_table()
    messagebox.showinfo("Success","Incident added!")

def export_excel():
    writer = pd.ExcelWriter("Emergency360_Report.xlsx", engine="openpyxl")
    df.to_excel(writer, sheet_name="Raw Data", index=False)
    writer.save()
    messagebox.showinfo("Exported","Excel report generated successfully!")

# GUI elements
frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Type").grid(row=0,column=0)
type_var = tk.StringVar()
tk.Entry(frame, textvariable=type_var).grid(row=0,column=1)

tk.Label(frame, text="Location").grid(row=0,column=2)
location_var = tk.StringVar()
tk.Entry(frame, textvariable=location_var).grid(row=0,column=3)

tk.Label(frame, text="Status").grid(row=1,column=0)
status_var = tk.StringVar()
tk.Entry(frame, textvariable=status_var).grid(row=1,column=1)

tk.Label(frame, text="Response Time (min)").grid(row=1,column=2)
response_var = tk.StringVar()
tk.Entry(frame, textvariable=response_var).grid(row=1,column=3)

tk.Button(frame, text="Add Incident", command=add_incident).grid(row=2,column=0,columnspan=2,pady=5)
tk.Button(frame, text="Export to Excel", command=export_excel).grid(row=2,column=2,columnspan=2,pady=5)

# Table
cols = ["ID","Incident Type","Location","Status","Response Time (min)","Reported At"]
tree = ttk.Treeview(root, columns=cols, show="headings")
for c in cols:
    tree.heading(c, text=c)
tree.pack(fill="both", expand=True, pady=10)

refresh_table()
root.mainloop()
