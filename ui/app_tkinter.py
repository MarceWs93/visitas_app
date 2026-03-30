import tkinter as tk
from tkinter import messagebox, ttk

class VisitaApp:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio # Recibe el servicio (Inyección de Dependencias)
        self.root.title("Gestión de Visitantes")

        # Variables de control para vincular los campos Entry
        self.cedula_var = tk.StringVar()
        self.nombre_var = tk.StringVar()
        self.motivo_var = tk.StringVar()

        self._configurar_ui()

    def _configurar_ui(self):
        # --- Formulario ---
        frame = tk.LabelFrame(self.root, text="Nuevo Visitante", padx=10, pady=10)
        frame.pack(padx=10, pady=10, fill="x")

        tk.Label(frame, text="Cédula:").grid(row=0, column=0)
        tk.Entry(frame, textvariable=self.cedula_var).grid(row=0, column=1)

        tk.Label(frame, text="Nombre:").grid(row=1, column=0)
        tk.Entry(frame, textvariable=self.nombre_var).grid(row=1, column=1)

        tk.Label(frame, text="Motivo:").grid(row=2, column=0)
        tk.Entry(frame, textvariable=self.motivo_var).grid(row=2, column=1)

        # --- Botones con eventos ---
        btn_reg = tk.Button(self.root, text="Registrar", command=self._registrar, bg="green", fg="white")
        btn_reg.pack(pady=2)

        btn_del = tk.Button(self.root, text="Eliminar Seleccionado", command=self._eliminar, bg="red", fg="white")
        btn_del.pack(pady=2)

        # --- Tabla (Treeview) ---
        self.tabla = ttk.Treeview(self.root, columns=("C", "N", "M"), show="headings")
        self.tabla.heading("C", text="Cédula")
        self.tabla.heading("N", text="Nombre")
        self.tabla.heading("M", text="Motivo")
        self.tabla.pack(padx=10, pady=10, fill="both", expand=True)

    def _registrar(self):
        # Llama al servicio y verifica el resultado para mostrar alertas
        exito = self.servicio.registrar_visitante(
            self.cedula_var.get(), self.nombre_var.get(), self.motivo_var.get()
        )
        if exito:
            messagebox.showinfo("Éxito", "Visitante registrado")
            self._actualizar_tabla()
            self._limpiar()
        else:
            messagebox.showerror("Error", "Complete todos los campos")

    def _eliminar(self):
        # Obtiene el ID (Cédula) de la fila seleccionada en el Treeview
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Aviso", "Seleccione un registro")
            return

        item = self.tabla.item(seleccion)
        cedula = str(item['values'][0]) # El primer valor es la cédula

        # Ejecuta la eliminación en el servicio y refresca la vista
        if self.servicio.eliminar_visitante(cedula):
            messagebox.showinfo("Eliminado", f"Cédula {cedula} borrada")
            self._actualizar_tabla()

    def _actualizar_tabla(self):
        # Limpia la tabla y la vuelve a llenar con los datos actuales del servicio
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        for v in self.servicio.listar_todos():
            self.tabla.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

    def _limpiar(self):
        self.cedula_var.set("")
        self.nombre_var.set("")
        self.motivo_var.set("")