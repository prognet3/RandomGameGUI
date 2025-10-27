
import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
import random
from PIL import Image, ImageTk

root = ttk.Window(themename="solar")
root.geometry("900x500")
root.title("random game project")
root.resizable(False, False)

def login():
    user = entry_username.get()
    passw = entry_password.get()
    if user == "admin" and passw == "admin":
        open_game_page()
    else:
        messagebox.showerror("error", "user or pass incorrect!!!!")

def open_game_page():
    root.withdraw()
    root_page2 = ttk.Toplevel(root)
    root_page2.geometry("600x500")
    root_page2.title("Game Page")
    root_page2.resizable(False, False)

    l_p2_title = ttk.Label(root_page2, text="Guess The Number", font=("calibri", 24, "bold"), bootstyle="info")
    l_p2_title.pack(pady=10)

    l_p2_help = ttk.Label(root_page2, text="The number between 1 and 3", font=("calibri", 14), bootstyle="info")
    l_p2_help.pack(pady=15)

    e_p2_input = ttk.Entry(root_page2, bootstyle="info")
    e_p2_input.pack(pady=25)

    var_random = random.randint(1,3)
    var_counter = ttk.IntVar(value=0)

    l_p2_result = ttk.Label(root_page2, text="", bootstyle="danger", font=("calibri", 16, "bold"))
    l_p2_result.pack(pady=27)

    def check_game():
        try:
            guess = int(e_p2_input.get())
        except ValueError:
            l_p2_result.config(text="please enter number!!!!!")
            return
        var_counter.set(var_counter.get()+1)

        if guess < var_random:
            l_p2_result.config(text="guess lt random number")
        elif guess > var_random:
            l_p2_result.config(text="guess gt random number")

        else:
            messagebox.showinfo("result", f'you win******************{var_counter.get()}')
            root_page2.destroy()
            root.deiconify()



    b1_p2 = ttk.Button(root_page2, text="Check", bootstyle="success-outline", width=15, command=check_game)
    b1_p2.pack(pady=30)

    b2_p2 = ttk.Button(root_page2, text="Exit", bootstyle="warning-outline", width=15, command=lambda: [root_page2.destroy(), root.deiconify()] )
    b2_p2.pack(pady=32)

    root_page2.mainloop()


l_frame = tk.Frame(root)
l_frame.place(x=0, y=0, width=450, height=500)

try:
    image = Image.open("Capture.JPG").resize((250, 250))
except:
    image = Image.new("RGB", (250,250), "#222")
photo = ImageTk.PhotoImage(image)
l_image = tk.Label(l_frame, image=photo)
l_image.place(relx=0.5, rely=0.5, anchor="center")

r_frame = tk.Frame(root)
r_frame.place(x=450, y=0, width=450, height=500)

l_welcome = ttk.Label(r_frame, text="Welcome To Game", font=("calibri", "28", "bold"), bootstyle="info")
l_welcome.place(x=50, y=10)
l_help = ttk.Label(r_frame, text="Please sign in dear", font=("calibri", "16", "bold"), bootstyle="light")
l_help.place(x=110, y=70)

l_username = ttk.Label(r_frame, text="Username:", font=("calibri", "14", "bold"), bootstyle="light")
l_username.place(x=30, y=150)

l_password = ttk.Label(r_frame, text="Password:", font=("calibri", "14", "bold"), bootstyle="light")
l_password.place(x=30, y=200)

entry_username = ttk.Entry(r_frame, bootstyle="info")
entry_username.place(x=150, y=150)

entry_password = ttk.Entry(r_frame, bootstyle="info", show="*")
entry_password.place(x=150, y=200)

b_login = ttk.Button(r_frame, text="login", bootstyle="success-outline", width=15, command=login)
b_login.place(x=160, y=250)

l_passwordrecovery = ttk.Label(r_frame, text="Forgot Password? ", font=("calibri", "16", "underline"), bootstyle="warning", cursor="hand2")
l_passwordrecovery.place(x=140, y=300)

root.mainloop()