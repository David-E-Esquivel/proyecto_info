import tkinter as tk
import time
from datetime import datetime
ventana = tk.Tk()
ventana.title('Notificador De Tarea')
ventana.geometry('400x200')
reloj = tk.Label(ventana, font =('Arial', 60), bg = 'blue', fg = 'white')

def hora():
    tiempo_actual = time.strftime('%H:%M:%S')
    reloj.config(text = tiempo_actual)
    ventana.after(1000, hora)

reloj.pack(anchor = 'center')

hora()

#mensaje
marco = tk.LabelFrame(ventana, text="Ingresar hora a la cual debe realizar tarea en formato 00:00:00")
marco.pack()
entrada_hora = tk.Entry(marco)
entrada_hora.pack()

mensaje = tk.Label(ventana, text="", font=('Arial', 20))
mensaje.pack()

# ventana secundaria
def segunda():
    nuevaventana = tk.Toplevel()
    nuevaventana.title("Ventana secundaria")
    etiqueta = tk.Label(nuevaventana, text="¡Llegó la hora!",font=('Arial', 30), bg='red', fg='white')
    etiqueta.pack()
    nuevaventana.deiconify()   
    nuevaventana.lift()        
    nuevaventana.focus_force() 




# alarma
def alarma():
    hora_actual = datetime.now().strftime("%H:%M:%S")
    hora_objetivo = entrada_hora.get()

    if hora_objetivo:  
        if hora_actual == hora_objetivo:
            mensaje.config(text="¡Es la hora de Realizar Tarea!", fg="green")
            segunda()  
        else:
            mensaje.config(text=f"Hora tarea {hora_objetivo}", fg="red")

    ventana.after(3000, alarma)  

# Botón 
boton = tk.Button(ventana, text="Inicio Alarma", command=alarma)
boton.pack()

ventana.mainloop()