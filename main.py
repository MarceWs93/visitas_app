import tkinter as tk
from servicios.visita_servicio import VisitaServicio
from ui.app_tkinter import VisitaApp

if __name__ == "__main__":
    root = tk.Tk()

    # Se instancia la lógica primero
    servicio = VisitaServicio()

    # Se pasa la lógica a la interfaz (Inyección de dependencias)
    app = VisitaApp(root, servicio)

    root.mainloop()  #fin