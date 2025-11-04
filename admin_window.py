import tkinter as tk
from tkinter import ttk, messagebox
from db_manager import conectar

class AdminWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Panel del Administrador")
        self.master.geometry("700x400")
        self.master.resizable(False, False)

        tk.Label(master, text="Inventario - Administrador", font=("Arial", 16, "bold")).pack(pady=10)

        # Tabla de productos
        self.tree = ttk.Treeview(master, columns=("ID", "Nombre", "Categoría", "Cantidad", "Precio"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(expand=True, fill="both")

        # Botones
        frame_btn = tk.Frame(master)
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Agregar", width=12, command=self.agregar_producto).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Editar", width=12, command=self.editar_producto).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Eliminar", width=12, command=self.eliminar_producto).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Actualizar", width=12, command=self.cargar_productos).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Salir", width=12, bg="red", fg="white", command=self.salir).pack(side="left", padx=5)
        tk.Button(frame_btn, text="Usuarios", width=12, bg="#3b82f6", fg="white", command=self.abrir_gestion_usuarios).pack(side="left", padx=5)


        self.cargar_productos()

    def abrir_gestion_usuarios(self):
        """Abre la ventana de gestión de usuarios."""
        import tkinter as tk
        from user_manager_window import UserManagerWindow

        win = tk.Toplevel(self.master)
        UserManagerWindow(win)


    def salir(self):
        """Cierra la sesión y regresa al login."""
        from login_window import LoginWindow
        self.master.destroy()  # Cierra la ventana actual

        import tkinter as tk
        root = tk.Tk()
        LoginWindow(root)
        root.mainloop()


    def cargar_productos(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT * FROM productos")
        for row in cur.fetchall():
            self.tree.insert("", "end", values=row)
        con.close()

    def agregar_producto(self):
        self.popup_editar("Agregar Producto")

    def editar_producto(self):
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Atención", "Seleccione un producto.")
            return
        datos = self.tree.item(item)["values"]
        self.popup_editar("Editar Producto", datos)

    def popup_editar(self, titulo, datos=None):
        win = tk.Toplevel(self.master)
        win.title(titulo)
        win.geometry("300x250")

        tk.Label(win, text="Nombre:").pack()
        e_nombre = tk.Entry(win)
        e_nombre.pack()
        tk.Label(win, text="Categoría:").pack()
        e_cat = tk.Entry(win)
        e_cat.pack()
        tk.Label(win, text="Cantidad:").pack()
        e_cant = tk.Entry(win)
        e_cant.pack()
        tk.Label(win, text="Precio:").pack()
        e_precio = tk.Entry(win)
        e_precio.pack()

        if datos:
            e_nombre.insert(0, datos[1])
            e_cat.insert(0, datos[2])
            e_cant.insert(0, datos[3])
            e_precio.insert(0, datos[4])

        def guardar():
            nombre, cat, cant, precio = e_nombre.get(), e_cat.get(), e_cant.get(), e_precio.get()
            con = conectar()
            cur = con.cursor()
            if datos:
                cur.execute("UPDATE productos SET nombre=?, categoria=?, cantidad=?, precio=? WHERE id=?",
                            (nombre, cat, cant, precio, datos[0]))
            else:
                cur.execute("INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (?, ?, ?, ?)",
                            (nombre, cat, cant, precio))
            con.commit()
            con.close()
            self.cargar_productos()
            win.destroy()

        tk.Button(win, text="Guardar", command=guardar).pack(pady=10)

    def eliminar_producto(self):
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Atención", "Seleccione un producto.")
            return
        id_prod = self.tree.item(item)["values"][0]
        con = conectar()
        cur = con.cursor()
        cur.execute("DELETE FROM productos WHERE id=?", (id_prod,))
        con.commit()
        con.close()
        self.cargar_productos()
        
