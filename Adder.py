# Simple Adder (Logic Practice) 
# Task: Create a mini-calculator that adds two numbers. 
# Title the window "Mini Adder". Create two Entry boxes. 
# Create a Button labeled "Add". Create a Label to show the result. 
# Functionality: When the button is clicked: Get the values from both entry boxes.
#  Convert them to integers (e.g., int(value)). Add them together and update the result label.

from tkinter import *

window = Tk()
window.title("Mini Adder")
window.geometry("500x250")

def Add():
    result = int(e1.get()) + int(e2.get())
    l3.config(text = "The Result Is " + str(result))
    

e1 = Entry(window)
e1.grid(row=2, column= 0)

e2 = Entry(window)
e2.grid(row=2, column= 2)

l1 = Label(window, text= "Number 1")
l1.grid(row=1, column= 0)

l2 = Label(window, text= "Number 2")
l2.grid(row=1, column= 2)

b1 = Button(window, text = "ADD", command = Add)
b1.grid(row=3, column= 1)

l3 = Label(window, text= "The Result Is ___", foreground="Blue", background="Grey", font= ("Calibri", 15))
l3.grid(row = 5, column = 1)

window.mainloop()