from tkinter import *



def login_request():
    username_input = username_entry.get()
    password_input = password_entry.get()
    usernames = ["Mike","Bob","Josh"]
    passwords = ["reddog","1234","joemama"]

    if username_input in usernames and password_input in passwords:
        label1.config(text="Welcome")
        userlabel.config(fg="black")
        passlabel.config(fg="black")
        print("Successfuly logged in\nUsername: {}\nPassword: {}\n\n".format(username_input,password_input))
    else:
        if username_input not in usernames and password_input in passwords:
            if username_input == "":
                label1.config(text="Input username")
                userlabel.config(fg="red")
                passlabel.config(fg="black")
                print("No username input found")
            else:
                label1.config(text="Username not found")
                userlabel.config(fg="red")
                passlabel.config(fg="black")
                print("Username not found\nUsername: {}\nPassword: {}\n\n".format(username_input,password_input))
        else:
            if password_input not in passwords and username_input in usernames:
                if password_input == "":
                    label1.config(text="Input Password")
                    passlabel.config(fg="red")
                    userlabel.config(fg="black")
                    print("No password input")
                else:
                    label1.config(text="Password not found")
                    passlabel.config(fg="red")
                    userlabel.config(fg="black")
                    print("Password not found\nUsername: {}\nPassword: {}\n\n".format(username_input,password_input))
            elif password_input not in passwords and username_input not in usernames:
                if password_input and username_input == "":
                    label1.config(text="Input username and password")
                    userlabel.config(fg="red")
                    passlabel.config(fg="red")
                    print("No username and password input")
                else: 
                    label1.config(text="Username and password not found")
                    userlabel.config(fg="red")
                    passlabel.config(fg="red")
                    print("Username and password not found\nUsername: {}\nPassword: {}\n\n".format(username_input,password_input))


usernames = ["Mike","Bob","Josh"]
passwords = ["reddog","1234","joemama"]
print("Available usernames:")
for i in range(0,len(usernames)):
    print(usernames[i])
print("Available passwords:")
for i in range(0,len(passwords)):
    print(passwords[i])

root = Tk()
root.geometry("500x400+400+400")
root.title("Login")
entryfont = ("Helvetica", "12")
textfont = ("Helvetica", "12")

userlabel = Label(root, text="\n\n\n\n\n\nUsername", font=textfont)
userlabel.pack()

username_entry = Entry(root, text="Username", font=entryfont)
username_entry.pack()

passlabel = Label(root, text="\nPassword", font=textfont)
passlabel.pack()

password_entry = Entry(root, text="Password", font=entryfont)
password_entry.pack()

spacer = Label(root, text="")
spacer.pack()

login_button = Button(root, text="Login", command=login_request, font=textfont)
login_button.pack()

label1 = Label(root, text="")
label1.pack()

root.mainloop()

