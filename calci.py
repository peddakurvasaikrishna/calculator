import tkinter as tk
root=tk.Tk()
root.title("Calculator")
root.geometry("400x550")
root.resizable(True,True)
root.configure(bg="black")
entry1=tk.Entry(root,font=("bold",20),bg="white",fg="black",bd=0,justify="right")
entry1.grid(row=0,column=0,columnspan=4,pady=12,padx=12,ipadx=10,ipady=8)
buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]
def press(v):
    entry1.insert(tk.END, v)
def clear():
    entry1.delete(0, tk.END)
def cal():
    try:
        result = eval(entry1.get())
        entry1.delete(0, tk.END)
        entry1.insert(tk.END, str(result))
    except Exception as e:
        entry1.delete(0, tk.END)
        entry1.insert(tk.END, "Error")
r=1
c=0
for i in buttons:
    cmd=cal if i == "=" else lambda x=i: entry1.insert(tk.END, x)
    tk.Button(root, text=i, font=("bold", 18),
               bg="white" if i in "+-*/=" else "white",
                 fg="black", bd=0,width=5,height=2, command=cmd).grid(row=r, column=c,columnspan=1, padx=5, pady=5)
    c += 1
    if c==4:
        c=0
        r+=1
tk.Button(root, text="Clear", font=("bold", 20), bg="red", fg="white", bd=0, width=22, height=1,command=clear).grid(row=r, column=c, columnspan=4, padx=5, pady=5)
root.mainloop()