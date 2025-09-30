import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime

class GestionParticipantes:
    def __init__(self):
        self.identificacion = ""
        self.nombre_completo = ""
        self.genero = ""
        self.tecnica_artistica = ""
        self.numero_clases = 0
        self.fecha_registro = ""
        self.costo_por_clase = 0.0

    def calcular_costo_total(self, numero_clases, costo_por_clase):
        return numero_clases * costo_por_clase

# Diccionario de costos por técnica
costos = {
    "Dibujo": 70000,
    "Pintura": 85000,
    "Escultura": 100000,
    "Fotografía": 90000,
    "Grabado": 75000
}

def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f'{width}x{height}+{x}+{y}')

# Ventana de Login
def mostrar_login():
    login_window = tk.Tk()
    login_window.title("Acceso a la aplicación")

    tk.Label(login_window, text="Aplicación: Gestión de Participantes").pack(pady=10)
    tk.Label(login_window, text="Autor: Sergio Efren Bolaños Acosta").pack(pady=5)
    tk.Label(login_window, text="Contraseña:").pack(pady=5)

    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack(pady=5)

    def validar_login():
        if password_entry.get() == "123":
            login_window.destroy()
            mostrar_registro()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    tk.Button(login_window, text="Ingresar", command=validar_login).pack(pady=10)

    # Centrar la ventana
    login_window.update_idletasks()
    center_window(login_window, 300, 200)

    login_window.mainloop()

# Ventana de Registro
def mostrar_registro():
    registro_window = tk.Tk()
    registro_window.title("Registro de Datos")

    tk.Label(registro_window, text="Identificación").pack()
    identificacion_entry = tk.Entry(registro_window)
    identificacion_entry.pack()

    tk.Label(registro_window, text="Nombre Completo").pack()
    nombre_entry = tk.Entry(registro_window)
    nombre_entry.pack()

    tk.Label(registro_window, text="Género").pack()
    genero_var = tk.StringVar(value="")  # Asegurar que ninguno esté seleccionado por defecto
    tk.Radiobutton(registro_window, text="Masculino", variable=genero_var, value="Masculino").pack()
    tk.Radiobutton(registro_window, text="Femenino", variable=genero_var, value="Femenino").pack()

    tk.Label(registro_window, text="Técnica Artística").pack()
    tecnica_combo = ttk.Combobox(registro_window, values=list(costos.keys()))
    tecnica_combo.pack()

    tk.Label(registro_window, text="Costo por Clase").pack()
    costo_entry = tk.Entry(registro_window, state="disabled")
    costo_entry.pack()

    def actualizar_costo(event):
        tecnica = tecnica_combo.get()
        if tecnica in costos:
            costo_entry.config(state="normal")
            costo_entry.delete(0, tk.END)
            costo_entry.insert(0, str(costos[tecnica]))
            costo_entry.config(state="disabled")

    tecnica_combo.bind("<<ComboboxSelected>>", actualizar_costo)

    tk.Label(registro_window, text="Número de Clases").pack()
    clases_entry = tk.Entry(registro_window)
    clases_entry.pack()

    # Instancia de la clase
    participante = GestionParticipantes()

    def guardar_registro():
        participante.identificacion = identificacion_entry.get()
        participante.nombre_completo = nombre_entry.get()
        participante.genero = genero_var.get()
        if not participante.genero:
            messagebox.showerror("Error", "Seleccione un género")
            return
        participante.tecnica_artistica = tecnica_combo.get()
        try:
            participante.numero_clases = int(clases_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Número de clases debe ser un entero")
            return
        participante.fecha_registro = datetime.now().strftime("%Y-%m-%d")
        try:
            participante.costo_por_clase = float(costo_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Seleccione una técnica válida")
            return
        messagebox.showinfo("Éxito", "Registro guardado")

    def mostrar_reporte():
        if not participante.identificacion:
            messagebox.showerror("Error", "Primero guarde el registro")
            return
        total = participante.calcular_costo_total(participante.numero_clases, participante.costo_por_clase)
        reporte_window = tk.Toplevel(registro_window)
        reporte_window.title("Reporte")

        tk.Label(reporte_window, text=f"Nombre: {participante.nombre_completo}").pack()
        tk.Label(reporte_window, text=f"ID: {participante.identificacion}").pack()
        tk.Label(reporte_window, text=f"Género: {participante.genero}").pack()
        tk.Label(reporte_window, text=f"Técnica: {participante.tecnica_artistica}").pack()
        tk.Label(reporte_window, text=f"Clases: {participante.numero_clases}").pack()
        tk.Label(reporte_window, text=f"Fecha Registro: {participante.fecha_registro}").pack()
        tk.Label(reporte_window, text=f"Costo por clase: ${participante.costo_por_clase:,.0f}").pack()
        tk.Label(reporte_window, text=f"Total a pagar: ${total:,.0f}").pack()

        tk.Button(reporte_window, text="Aceptar", command=reporte_window.destroy).pack(pady=10)

        # Centrar la ventana de reporte
        reporte_window.update_idletasks()
        center_window(reporte_window, 300, 300)

    def salir():
        if messagebox.askyesno("Salir", "¿Realmente quiere salir?"):
            registro_window.destroy()

    tk.Button(registro_window, text="Guardar Registro", command=guardar_registro).pack(side=tk.LEFT, padx=10, pady=20)
    tk.Button(registro_window, text="Calcular Costo / Mostrar Reporte", command=mostrar_reporte).pack(side=tk.LEFT, padx=10, pady=20)
    tk.Button(registro_window, text="Salir", command=salir).pack(side=tk.LEFT, padx=10, pady=20)

    # Centrar la ventana
    registro_window.update_idletasks()
    center_window(registro_window, 400, 400)

    registro_window.mainloop()

# Iniciar la aplicación
mostrar_login()