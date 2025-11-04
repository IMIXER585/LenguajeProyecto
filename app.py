from login_window import LoginWindow
import tkinter as tk
import db_manager

if __name__ == "__main__":
    # Inicializa la base de datos si no existe
    db_manager.crear_bd_si_no_existe()

    # Inicia la ventana de login
    root = tk.Tk()
    app = LoginWindow(root)
    root.mainloop()
