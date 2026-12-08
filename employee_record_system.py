# Employee Record System

# Import the required module
import tkinter as tk

# Employee records in a list
employees = []

# List of five departments
departments = ['Human Resources', 'Finance', 'Information Technology',
               'Marketing', 'Operations']

# Create main window
main_window = tk.Tk()
# Set up window size
main_window.geometry('800x640')
# Window title
main_window.title('Employee Record System')

department = tk.StringVar()
department.set('Select Department')

full_time = tk.BooleanVar(value = False)

# Check employee information
def check_employee():
    name = name_entry.get().strip()
    selected_department = department.get()

# Show warning if name is empty
    if name == '':
        error_label.config(text = 'Please enter employee name.')
        return None
# Show warning if department is not selected
    elif selected_department == 'Select Department':
        error_label.config(text = 'Please select a department.')
        return None
# Check if employee is full-time or part-time
    else:
        if full_time.get() == True:
            status = 'Full-Time'
        else:
            status = 'Part-Time'
        error_label.config(text='')
        return {'name': name, 'department': selected_department, 'status': status}

# Display employee records in Listbox
def display_employee():
    employee_listbox.delete(0, tk.END)
    for employee in employees:
        record = (employee['name'] + ' | ' + employee['department'] + ' | ' + employee['status'])
        employee_listbox.insert(tk.END, record)

# Clear input fields after adding or editing
def clear_inputs():
    name_entry.delete(0, tk.END)
    department.set('Select Department')
    full_time.set(False)
    employee_listbox.selection_clear(0, tk.END)

# Add employee when Add employee button is clicked
def add_employee():
    new_employee = check_employee()
    if new_employee is not None:
        employees.append(new_employee)
        display_employee()
        clear_inputs()

# Edit employee when Edit employee button is clicked
def edit_employee():
    selected = employee_listbox.curselection()
    if not selected:
        error_label.config(
            text = 'Please select an employee from the list to edit.')
        return

# Update changes made by user
    update_employee = check_employee()
    if update_employee is not None:
        index = selected[0]
        employees[index] = update_employee
        display_employee()
        clear_inputs()

# Show selected employee's information in input field
def select_employee(event):
    selected = employee_listbox.curselection()
    if selected:
        index = selected[0]
        employee = employees[index]
# Show employee name in entry widget
        name_entry.delete(0, tk.END)
        name_entry.insert(0, employee['name'])
# Show employee's department in menu
        department.set(employee['department'])
# Check or uncheck button based on employment status
        if employee['status'] == 'Full-Time':
            full_time.set(True)
        else:
            full_time.set(False)

# Quit application
def quit_application():
    main_window.destroy()

# Application title with border
title_label = tk.Label(main_window, text = 'Employee Record System',
                       font = ('Arial', 18, 'bold'), relief = 'ridge',
                       borderwidth = 2, padx = 12, pady = 8)
title_label.pack(pady = 15)

# Frame for input fields
form_frame = tk.Frame(main_window)
form_frame.pack(pady = 5)

# Employee name label with border
name_label = tk.Label(form_frame, text = 'Employee Name:', relief = 'solid',
                      borderwidth = 1, padx = 8, pady = 5, width = 18)
name_label.grid(row = 0, column = 0, padx = 10, pady = 8)

# Entry widget for employee name
name_entry = tk.Entry(form_frame, width = 38)
name_entry.grid(row = 0, column = 1, padx = 10, pady = 8, ipady = 5)

# Department label with border
department_label = tk.Label(form_frame, text = 'Department:', relief = 'solid',
                            borderwidth = 1, padx = 8, pady = 5, width = 18)
department_label.grid(row = 1, column = 0, padx = 10, pady = 8,)

# Option menu to select department
department_menu = tk.OptionMenu(form_frame, department, *departments)
department_menu.grid(row = 1, column = 1, padx = 10, pady = 8, sticky = 'w')

# Employment status label with border
status_label = tk.Label(form_frame, text = 'Employment Status:', relief = 'solid',
                        borderwidth = 1, padx = 8, pady = 5, width = 18)
status_label.grid(row = 2, column = 0, padx = 10, pady = 8,)

# Checkbutton (check = Full-time, unchecked = Part-time)
status_checkbox = tk.Checkbutton(form_frame,
                                text = 'Full-Time (unchecked = Part-Time',
                                variable = full_time)

# Checkbox next to Employment Status label
status_checkbox.grid(row = 2, column = 1, padx = 10, pady = 8, sticky = 'w')

# Frame for add and edit buttons
button_frame = tk.Frame(main_window)
button_frame.pack(pady = 12)

# Add employee button
add_button = tk.Button(button_frame, text = 'Add Employee',
                       command = add_employee, width = 17, padx = 5, pady = 5)
add_button.pack(side = 'left', padx = 10)

# Edit employee button
edit_button = tk.Button(button_frame, text = 'Edit Employee',
                        command = edit_employee, width = 17, padx = 5, pady = 5)
edit_button.pack(side = 'left', padx = 10)

# Label to show missing information
error_label = tk.Label(main_window, text='', fg='red')
error_label.pack(pady=5)

# Employee record display label
record_label = tk.Label(main_window, text = 'Employee Record Display',
                        font = ('Arial', 12, 'bold'), relief = 'solid',
                        borderwidth = 1, padx = 10, pady = 5)
record_label.pack(pady = 5)

# Frame for listbox and scrollbar
list_frame = tk.Frame(main_window)
list_frame.pack(padx = 15, pady = 5)

# Listbox to show employee name, department and status
employee_listbox = tk.Listbox(list_frame, height = 9, width = 78,
                              selectmode = tk.SINGLE, exportselection = False,
                              relief = 'sunken', borderwidth = 2)

# Scrollbar for listbox
scrollbar = tk.Scrollbar(list_frame, orient = 'vertical',
                         command = employee_listbox.yview)

# Listbox to scrollbar
employee_listbox.config(yscrollcommand = scrollbar.set)

# Listbox on left and scrollbar on right
employee_listbox.pack(side = 'left')
scrollbar.pack(side = 'right', fill = 'y')

# Select employee when user selects a employee
employee_listbox.bind('<<ListboxSelect>>', select_employee)

# Quit button
quit_button = tk.Button(main_window, text = 'Quit', command = quit_application,
                        width = 17, padx = 5, pady = 5)
quit_button.pack(pady = 12)

main_window.mainloop()