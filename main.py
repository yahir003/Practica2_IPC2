import tkinter as tk
from tkinter import ttk, messagebox
from cola import Cola, tiempo_especialidad
from grafico import graficar_cola

cola = Cola()

def registrar_paciente():
    nombre = entry_nombre.get().strip()
    edad = entry_edad.get().strip()
    especialidad = combo_especialidad.get()

    if not nombre or not edad or not especialidad:
        messagebox.showwarning("Error", "Complete todos los campos")
        return

    if not edad.isdigit() or int(edad) <= 0:
        messagebox.showwarning("Error", "La edad debe ser un número válido mayor a 0")
        return

    tiempo = tiempo_especialidad(especialidad)
    cola.encolar(nombre, int(edad), especialidad, tiempo)
    actualizar_lista()
    graficar_cola(cola, label_imagen)
    messagebox.showinfo("Registro", f"Paciente {nombre} registrado con éxito.")

def atender_paciente():
    paciente = cola.desencolar()
    if paciente:
        actualizar_lista()
        graficar_cola(cola, label_imagen)
        messagebox.showinfo("Atención", f"Atendiendo a {paciente.nombre} ({paciente.especialidad})")
    else:
        messagebox.showinfo("Atención", "No hay pacientes en espera.")

def actualizar_lista():
    for item in lista_pacientes.get_children():
        lista_pacientes.delete(item)
    actual = cola.frente
    tiempo_acumulado = 0
    while actual:
        tiempo_acumulado += actual.tiempo
        lista_pacientes.insert("", "end", values=(actual.nombre, actual.edad, actual.especialidad, tiempo_acumulado))
        actual = actual.siguiente

# --- Interfaz ---
ventana = tk.Tk()
ventana.title("Sistema de Turnos Médicos")
ventana.geometry("650x550")

frame_registro = tk.Frame(ventana)
frame_registro.pack(pady=10)

tk.Label(frame_registro, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
entry_nombre = tk.Entry(frame_registro)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_registro, text="Edad:").grid(row=1, column=0, padx=5, pady=5)
entry_edad = tk.Entry(frame_registro)
entry_edad.grid(row=1, column=1)

tk.Label(frame_registro, text="Especialidad:").grid(row=2, column=0, padx=5, pady=5)
combo_especialidad = ttk.Combobox(frame_registro, values=("Medicina General", "Pediatría", "Ginecología", "Dermatología"))
combo_especialidad.grid(row=2, column=1)

btn_registrar = tk.Button(frame_registro, text="Registrar", command=registrar_paciente)
btn_registrar.grid(row=3, column=0, pady=10)

btn_atender = tk.Button(frame_registro, text="Atender", command=atender_paciente)
btn_atender.grid(row=3, column=1, pady=10)

cols = ("Nombre", "Edad", "Especialidad", "Tiempo Espera")
lista_pacientes = ttk.Treeview(ventana, columns=cols, show="headings")
for col in cols:
    lista_pacientes.heading(col, text=col)
lista_pacientes.pack(fill="both", expand=True, padx=10, pady=10)

label_imagen = tk.Label(ventana)
label_imagen.pack(pady=10)

ventana.mainloop()
