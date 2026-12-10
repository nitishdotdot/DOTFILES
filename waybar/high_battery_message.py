import tkinter as tk

root = tk.Tk()
root.title("highbatterymessage")
root.attributes("-fullscreen", True)
root.configure(bg="black")
tk.Label(root, text="!!!!BATTERY FULL!!!!\nREMOVE THE CHARGER", fg="green", bg="black",
         font=("Sans", 80)).pack(expand=True)
root.bind("<Escape>", lambda e: root.destroy())
root.after(10000, root.destroy)  # auto-close after 10s
root.mainloop()
