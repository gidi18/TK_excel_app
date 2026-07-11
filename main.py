import tkinter as tk
from tkinter import ttk
import openpyxl


combo_list = ["Subscribed", "Not Subscribed", "Other"]

#switches between light an dark mode using the toggle switch widget
def toggle_mode():
	if mode_switch.instate(["selected"]):
		style.theme_use("forest-light")
	else:
		style.theme_use("forest-dark")




#Pulls data from excel in display in table widget
def load_data():
	path = "/Users/mac/Desktop/python_scrips/TK_excel_app/people.xlsx"
	workbook = openpyxl.load_workbook(path)
	sheet = workbook.active

	list_values = list(sheet.values)
	print(list_values)

	for col_name in list_values[0]:
		treeview.heading(col_name, text=col_name)
	
	for value_tuple in list_values[1:]:
		treeview.insert('', tk.END, values=value_tuple)




def insert_row():
	name = name_entry.get()
	age = int(age_spinbox.get())
	subscription_status = status_combobox.get()
	employment_status = "Employed" if a.get() else "Unemployed"

	print(name, age, subscription_status, employment_status)

	# Insert row into Excel sheet
	path = "/Users/mac/Desktop/python_scrips/TK_excel_app/people.xlsx"
	workbook = openpyxl.load_workbook(path)
	sheet = workbook.active
	row_values = [name, age, subscription_status, employment_status]
	sheet.append(row_values)
	workbook.save(path)

	# Insert row into treeview
	treeview.insert('', tk.END, values=row_values)

	

	# Clear the values
	name_entry.delete(0, "end")
	name_entry.insert(0, "Name")
	age_spinbox.delete(0, "end")
	age_spinbox.insert(0, "Age")
	status_combobox.set(combo_list[0])
	checkbutton.state(["!selected"])



	
#main window
root = tk.Tk()



#this block handles styling 
style = ttk.Style(root)
root.tk.call("source", "forest-light.tcl")
root.tk.call("source", "forest-dark.tcl")
style.theme_use("forest-dark")


#Populating the main window(root)
frame = ttk.Frame(root) #this is the main frame that holds everything else(widgets) inside root
frame.pack()


#---entry form---

#Creating a widget takes two steps

widgets_frame = ttk.LabelFrame(frame, text="Insert Row") #Define the widget
#Add one of the geometry managers(pack, place, grid)to postion and add the widget to the screen
widgets_frame.grid(row=0, column=0, padx=20, pady=10)


#Name widget
name_entry = ttk.Entry(widgets_frame)
#these two lines add placeholder text and clears the field when focussed in
name_entry.insert(0, "Name")
name_entry.bind("<FocusIn>", lambda e: name_entry.delete('0', 'end'))
#sticky="ew" forces a widget to stretch horizontally from the East (right) edge to the West (left) edge of its grid cell
name_entry.grid(row=0, column=0, padx=5, pady=(0,5),sticky="ew") 


#Spinbox widget
age_spinbox = ttk.Spinbox(widgets_frame, from_=18, to=100)
age_spinbox.insert(0, "Age")
age_spinbox.grid(row=1, column=0, padx=5, pady=5,sticky="ew")


#ComboBox widget
status_combobox = ttk.Combobox(widgets_frame, values=combo_list)
status_combobox.current(0)
status_combobox.grid(row=2, column=0, padx=5, pady=5,sticky="ew")

#CheckBox widget
a = tk.BooleanVar()
checkbutton = ttk.Checkbutton(widgets_frame, text="Employed", variable=a)
checkbutton.grid(row=3, column=0, padx=5, pady=5,sticky="nsew")


#Button widget
button = ttk.Button(widgets_frame, text="Insert", command=insert_row)
button.grid(row=4, column=0, padx=5, pady=5,sticky="nsew")


#Seperator widget
separator = ttk.Separator(widgets_frame)
separator.grid(row=5, column=0, padx=(20, 10), pady=10, sticky="ew")

#Toggle switch widget
mode_switch = ttk.Checkbutton(widgets_frame, text="Mode", style="Switch", command=toggle_mode)#the command variable links your widget to a certain function you create
mode_switch.grid(row=6, column=0, padx=5, pady=10, sticky="nsew")


#---end---

#---preview table---

treeFrame = ttk.Frame(frame)
treeFrame.grid(row=0, column=1, pady=10)

#Scrollbar widget
treeScroll = ttk.Scrollbar(treeFrame)
treeScroll.pack(side="right", fill="y")

cols = ("Name", "Age", "Subscription", "Employment")

#Table widget
treeview = ttk.Treeview(treeFrame, show="headings",yscrollcommand=treeScroll.set, columns=cols, height=13)

#Adjusting the width of the collums
treeview.column("Name", width=100)
treeview.column("Age", width=50)
treeview.column("Subscription", width=100)
treeview.column("Employment", width=100)

treeview.pack()
treeScroll.config(command=treeview.yview)

load_data()



root.mainloop()


