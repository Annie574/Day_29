from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip

FILE = "data.txt"

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_list = [choice(letters) for _ in range(randint(8, 10))]
    password_list += [choice(symbols) for _ in range(randint(2, 4))]
    password_list += [choice(numbers) for _ in range(randint(2, 4))]

    shuffle(password_list)
    password = "".join(password_list)
    entry_password.insert(0, password)
    pyperclip.copy(password) # >> can be taken directly form entry fyi

# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    # website = entry_website.get() >> StringVar() for Entry is NOT NEEDED!!!
    if len(entry_website.get()) == 0 or len(entry_password.get()) == 0:
        messagebox.showwarning(title="Empty credentials!", message="Please fill all boxes.")

    else:
        # messagebox.showinfo(title="Title", message="Message")
        is_ok = messagebox.askokcancel(title=entry_website.get(), message=f"These are the detailes entered: \n"
                                                                      f"Email: {entry_username.get()} \n"
                                                                      f"Password: {entry_password.get()} \n"
                                                                      f"Is it ok to save?")

        if is_ok:
            with open(FILE, mode="a") as file:
                file.write(f"{website_name.get()} | {username.get()} | {password.get()}\n")
            entry_website.delete(0,END)
            entry_password.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

# Place image at the center >> Canvas Widget
canvas = Canvas(width=200, height=200)
lock_img = PhotoImage(file = "logo.png")
canvas.create_image(100, 100, image=lock_img)
canvas.grid(column=1, row=0)

# Website Label
label_website = Label(text="Website:")
label_website.grid(column = 0, row=1, sticky="e")

# Email/Username Label
label_username = Label(text="Email/Username:")
label_username.grid(column = 0, row=2)

# Password Label
label_password = Label(text="Password:")
label_password.grid(column = 0, row=3, sticky="e")

# Website Entry
website_name = StringVar()
entry_website = Entry(width=53, textvariable=website_name)
entry_website.grid(row=1, column=1, columnspan=2, sticky="w")
entry_website.focus()

# Username Entry
username= StringVar()
entry_username = Entry(width=53, textvariable=username)
entry_username.grid(row=2, column=1, columnspan=2, sticky="w")
entry_username.insert(0, "agnieszka.babicz@cognizant.com")

# Password Entry
password = StringVar()
entry_password = Entry(width=34, textvariable=password)
entry_password.grid(row=3, column=1, sticky="w")

# Generate Password Button
button_pwd_generate = Button(text="Generate Password", command=generate_password)
button_pwd_generate.grid(row=3, column=2, sticky="w")

# Add Button
button_add = Button(text="Add", command=save)
button_add.config(width=45)
button_add.grid(row=4, column=1, columnspan=2, sticky="w")

window.mainloop()