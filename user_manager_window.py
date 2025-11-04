import tkinter as tk
from tkinter import ttk, messagebox
from db_manager import conectar


class UserManagerWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Gestión de Usuarios")
        self.master.geometry("500x350")
        self.master.resizable(False, False)

        tk.Label(master, text="Gestión de Usuarios", font=("Arial", 14, "bold")).pack(pady=10)

        # Tabla de usuarios
        self.tree = ttk.Treeview(master, columns=("ID", "Nombre", "Usuario", "Rol"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110)
        self.tree.pack(expand=True, fill="both", pady=5)

        # Botones
        frame_btn = tk.Frame(master)
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Agregar", width=12, command=self.agregar_usuario).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Eliminar", width=12, command=self.eliminar_usuario).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Actualizar", width=12, command=self.cargar_usuarios).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Cerrar", width=12, command=self.master.destroy).pack(side="left", padx=5)

        self.cargar_usuarios()

    # ===================== CARGAR USUARIOS =====================
    def cargar_usuarios(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT id, nombre, usuario, rol FROM usuarios")
        for row in cur.fetchall():
            self.tree.insert("", "end", values=row)
        con.close()

    # Estamos agregando usuarios aaaaaaaaa
    def agregar_usuario(self):
        win = tk.Toplevel(self.master)
        win.title("Agregar Usuario")
        win.geometry("300x250")

        tk.Label(win, text="Nombre:").pack()
        e_nombre = tk.Entry(win)
        e_nombre.pack()

        tk.Label(win, text="Usuario:").pack()
        e_usuario = tk.Entry(win)
        e_usuario.pack()

        tk.Label(win, text="Contraseña:").pack()
        e_contra = tk.Entry(win, show="*")
        e_contra.pack()

        tk.Label(win, text="Rol:").pack()
        rol_var = tk.StringVar(value="empleado")
        tk.OptionMenu(win, rol_var, "admin", "empleado").pack()

        def guardar():
            nombre = e_nombre.get()
            usuario = e_usuario.get()
            contra = e_contra.get()
            rol = rol_var.get()

            if not (nombre and usuario and contra):
                messagebox.showwarning("Atención", "Complete todos los campos.")
                return

            con = conectar()
            cur = con.cursor()
            try:
                cur.execute(
                    "INSERT INTO usuarios (nombre, usuario, contrasena, rol) VALUES (?, ?, ?, ?)",
                    (nombre, usuario, contra, rol)
                )
                con.commit()
                messagebox.showinfo("Éxito", "Usuario agregado correctamente.")
                win.destroy()
                self.cargar_usuarios()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo agregar el usuario.\n{e}")
            finally:
                con.close()

        tk.Button(win, text="Guardar", command=guardar).pack(pady=10)

    # ===================== ELIMINAR USUARIO =====================
    def eliminar_usuario(self):
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Atención", "Seleccione un usuario.")
            return

        id_user = self.tree.item(item)["values"][0]
        rol = self.tree.item(item)["values"][3]  # columna del rol

        # Protección: no permitir eliminar al admin principal
        if rol.lower() == "admin":
            messagebox.showwarning("Atención", "No puedes eliminar el usuario administrador principal.")
            return

        # Confirmación antes de eliminar
        respuesta = messagebox.askyesno("Confirmar", "¿Seguro que deseas eliminar este usuario?")
        if not respuesta:
            return

        # Eliminar usuario
        con = conectar()
        cur = con.cursor()
        cur.execute("DELETE FROM usuarios WHERE id=?", (id_user,))
        con.commit()
        con.close()

        messagebox.showinfo("Eliminado", "Usuario eliminado correctamente.")
        self.cargar_usuarios()
