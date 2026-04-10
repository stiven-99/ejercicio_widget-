import tkinter as Ventana
from tkinter import messagebox


def inicio_sesion(dato):
    messagebox.showinfo(title="INICIO DE SESION",message="se a iniciado la sesion del usuario")
    print("se a iniciado la sesion del usuario")
    print("usuario", dato.get())
#crear la ventana
obj_ventana = Ventana.Tk()
obj_ventana.title("Inicio de sesion")
obj_ventana.geometry("800x800")
obj_ventana.config(bg="red") 

#----------crear los widget -- elementos de interaccion con el usuario -----------
# frame ---> contenedor para organizar los widgets del formulario
frame_formulario = Ventana.Frame(obj_ventana, bg="white", padx=20, pady=20)
frame_formulario.pack()

# label y entry (usuario)
label_usuario=Ventana.Label(frame_formulario, text="¿cual es tu nombre de usuario?")
label_usuario.pack()
entry_usuario=Ventana.Entry(frame_formulario)
entry_usuario.pack()

# label y entru (contraseña)
label_contraseña = Ventana.Label(frame_formulario, text="¿cual es tu contraseña?")
label_contraseña.pack()
entry_contraseña = Ventana.Entry(frame_formulario)
entry_contraseña.pack()

# radiobutton (genero)
label_genero = Ventana.Label(frame_formulario, text="seleccione su genero")
label_genero.pack()
opcion = Ventana.IntVar()
radiobutton_genero1 = Ventana.Radiobutton(frame_formulario, text="masculino", variable=opcion, value=1)
radiobutton_genero2 = Ventana.Radiobutton(frame_formulario, text="femenino", variable=opcion, value=2)
radiobutton_genero1.pack()
radiobutton_genero2.pack()

# menubutton
menubutton = Ventana.Menubutton(frame_formulario, text="seleccione su area de interes (haga clic aqui)")
menubutton.pack()
menu = Ventana.Menu(menubutton)
menubutton.config(menu=menu)
menu.add_command(label="desarrollo web")
menu.add_command(label="programacion de software")
menu.add_command(label="ciencia de datos")

# listbox
label_lenguaje = Ventana.Label(frame_formulario, text="¿cual es su lenguaje de programacion favorito?")
label_lenguaje.pack()
lista = Ventana.Listbox(frame_formulario, width=10, height=3)
lista.pack()
lista.insert(1, "python")
lista.insert(2, "java")
lista.insert(3, "c++")

# checkbutton
checkbutton_termino = Ventana.BooleanVar()
checkbutton_terminos = Ventana.Checkbutton(frame_formulario, text="¿acepto terminos y condiciones?", variable=checkbutton_termino)
checkbutton_terminos.pack()

# message 
mensaje = Ventana.Message(frame_formulario, text="complete el formulario para registrarse en el sistema")
mensaje.pack()

# button
boton_inicio=Ventana.Button(frame_formulario, text="Iniciar Sesion", command=lambda: inicio_sesion(entry_usuario))
boton_inicio.pack()

# canvas
canvas = Ventana.Canvas(obj_ventana, width=300, height=200, bg="white")
canvas.pack()

canvas.create_rectangle(50, 50, 150, 120, fill="blue")
canvas.create_oval(170, 50, 250, 130, fill="green")
canvas.create_text(150, 170, text="figuras geometricas")

obj_ventana.mainloop()