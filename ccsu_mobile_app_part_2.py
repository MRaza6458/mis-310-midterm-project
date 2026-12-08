# Project two Part two

#import
from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

# Window setup
window = Tk()
window.title('CCSU Mobile App')
window.geometry("750x780")
window.resizable(0, 0)
window.configure(bg='#99BADD')

# Make white in logo transparent and show it
img = Image.open('logo1.PNG')
# Pillow>=10 changed ANTIALIAS; this keeps it compatible
try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
data = img.get_flattened_data()
newData = []

for item in data:
# if pixel is white, make it transparent; else keep it
    if item[:3] == (255, 255, 255):
        newData.append((255, 255, 255, 0))
    else:
        newData.append(item)

img.putdata(newData)
img.save("transparent.png")

logo = Image.open("transparent.png")
logo = ImageTk.PhotoImage(logo)
logoLabel = Label(window, image=logo, bg='#99BADD')
logoLabel.place(x=1, y=1)

data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

# Label used to display results
lb = Label(window, justify="left", bg="#99BADD", anchor="w", font=('Arial', 13))
lb.place(x=50, y=220)

# button 1: calendar
def calendar():
    df = pd.DataFrame(data, columns=['CalendarDate'])
    selected_rows = df[~df['CalendarDate'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=50, y=220)

# button 2: buildings
def building():
    df = pd.DataFrame(data, columns=['Buildings'])
    selected_rows = df[~df['Buildings'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=50, y=220)

# button 3: faculty
def faculty():
    df = pd.DataFrame(data, columns=['FacultyName'])
    selected_rows = df[~df['FacultyName'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=50, y=220)

# School of Business list
business_departments = [
    'Accounting',
    'Finance',
    'Management & Organization',
    'Marketing',
    'Management Information Systems (MIS)',
    'Business Analytics'
]

# Button 4: School of Business
def school_business():
    output = 'School of Business Departments:\n'

    for value in business_departments:
        output = output + '- ' + value + '\n'

    lb.config(text=output)
    lb.place(x=50, y=220)

# MIS Department list
mis_courses = [
    'Intro to MIS',
    'Database Management',
    'Systems Analysis & Design',
    'Business Analytics / Data Visualization',
    'Networks & Information Security',
    'Project Management',
    'Python for Business Applications'
]

# Button 5: MIS Department
def mis_department():
    output = 'MIS Department Core Courses:\n'

    for value in mis_courses:
        output = output + '- ' + value + '\n'

    lb.config(text=output)
    lb.place(x=50, y=220)

# Row one of buttons
button1 = Button(window, text='Calendar', command=calendar,
                 bg="#0033A0", fg="white")
button1.place(x=50, y=110)

button2 = Button(window, text='Buildings', command=building,
                 bg="#0033A0", fg="white")
button2.place(x=150, y=110)

button3 = Button(window, text='Faculty', command=faculty,
                 bg="#0033A0", fg="white")
button3.place(x=250, y=110)

# Row two of buttons
button4 = Button(window, text='School of Business',command=school_business,
                 bg='#0033A0', fg='white')
button4.place(x=50, y=160)

button5 = Button(window, text='MIS Department',command=mis_department,
                 bg='#0033A0', fg='white')
button5.place(x=250, y=160)

window.mainloop()