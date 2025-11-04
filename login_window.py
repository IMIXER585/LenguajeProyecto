import tkinter as tk
from tkinter import messagebox
from db_manager import verificar_usuario
from admin_window import AdminWindow
from employee_window import EmployeeWindow

class LoginWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Inicio de Sesión")
        self.master.geometry("300x200")
        self.master.resizable(False, False)

        tk.Label(master, text="Usuario").pack(pady=5)
        self.usuario = tk.Entry(master)
        self.usuario.pack()

        tk.Label(master, text="Contraseña").pack(pady=5)
        self.contrasena = tk.Entry(master, show="*")
        self.contrasena.pack()

        tk.Button(master, text="Ingresar", command=self.login).pack(pady=10)

    def login(self):
        user = self.usuario.get()
        pwd = self.contrasena.get()
        datos = verificar_usuario(user, pwd)

        if datos:
            nombre, rol = datos  # Extraemos nombre y rol del usuario

        if rol == "admin":
            messagebox.showinfo("Acceso", f"Bienvenido Administrador {nombre}.")
            self.master.destroy()
            import tkinter as tk
            root = tk.Tk()
            AdminWindow(root)
            root.mainloop()

        elif rol == "empleado":
            messagebox.showinfo("Acceso", f"Bienvenido Empleado {nombre}.")
            self.master.destroy()
            import tkinter as tk
            root = tk.Tk()
            EmployeeWindow(root)
            root.mainloop()

        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")

