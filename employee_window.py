import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from db_manager import conectar

class EmployeeWindow:
    def __init__(self, master):
        self.master = master
        self.master.title("Panel del Empleado")
        self.master.geometry("700x400")
        self.master.resizable(False, False)

        tk.Label(master, text="Inventario - Empleado", font=("Arial", 16, "bold")).pack(pady=10)

        self.tree = ttk.Treeview(master, columns=("ID", "Nombre", "Categoría", "Cantidad", "Precio"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)
        self.tree.pack(expand=True, fill="both")

        tk.Button(master, text="Actualizar Stock", command=self.actualizar_stock).pack(pady=10)
        self.cargar_productos()

    def cargar_productos(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        con = conectar()
        cur = con.cursor()
        cur.execute("SELECT * FROM productos")
        for row in cur.fetchall():
            self.tree.insert("", "end", values=row)
        con.close()

    def actualizar_stock(self):
        item = self.tree.focus()
        if not item:
            messagebox.showwarning("Atención", "Seleccione un producto.")
            return
        id_prod = self.tree.item(item)["values"][0]
        cantidad_nueva = simpledialog.askinteger("Actualizar Stock", "Ingrese nueva cantidad:")
        if cantidad_nueva is not None:
            con = conectar()
            cur = con.cursor()
            cur.execute("UPDATE productos SET cantidad=? WHERE id=?", (cantidad_nueva, id_prod))
            con.commit()
            con.close()
            self.cargar_productos()
