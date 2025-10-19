import tkinter as tk
root=tk.Tk()

root.title("form inputs")

root.geometry("400x400")

heading=tk.Label(root,text="welcome")

heading.grid(row=0,column=1,pady=15)


field1=tk.Label(root,text="Name")
field1.grid(row=1,column=0,pady=10)
input1=tk.Entry(root)
input1.grid(row=1,column=1,pady=10)

field2=tk.Label(root,text="Gender")
field2.grid(row=2,column=0,pady=10)
input2=tk.Entry(root)
input2.grid(row=2,column=1,pady=10)

field3=tk.Label(root,text="country")
field3.grid(row=3,column=0,pady=10)
input3=tk.Entry(root)
input3.grid(row=3,column=1,pady=10)

field4=tk.Label(root,text="date of birth")
field4.grid(row=4,column=0,pady=10)
input4=tk.Entry(root)
input4.grid(row=4,column=1,pady=10)

field5=tk.Label(root,text="address")
field5.grid(row=5,column=0,pady=10)
input5=tk.Entry(root)
input5.grid(row=5,column=1,pady=10)

submit_btn=tk.Button(root,text="Submit",bg="blue",fg="red")
submit_btn.grid(row=6, column=0, columnspan=3, pady=20 )

tk.mainloop()
