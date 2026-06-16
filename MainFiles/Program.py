#Intialise Windows
from tkinter import *
root = Tk()
root.title("Quizzlet")
root.geometry("1200x800")
root.resizable(False,False)

current_page = None #Acts as a changable variable which is used to change frames

def page_switch (page_function): #Defines Variable that changes to the different Pages. page_function is the page you want to switch
    global current_page #Changes variable outside the def
    if current_page is not None:
        current_page.destroy() #removes current page
    
    current_frame = tk.Frame(root) #Creates a new frame 
    current_frame.pack(fill="both", expand=True) #New frame fills the Next page
    page_function(current_frame) #displays the new page

def load_home(frame):
    label = root.Label(frame, text="home", font=("Arial", 14))
    label.place(y=100, x=100)

page_switch(load_home)
root.mainloop()
