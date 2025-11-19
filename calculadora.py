from tkinter import Tk,Frame,Label,Button,Entry

ventana = Tk()
ventana.geometry("640x320")
ventana.title("Mi primera app")
ventana.iconbitmap("C:\\Users\\ANDRE\\Desktop\\tarea de algoritmica\\calculadora.ico")
ventana.resizable(False,False)

contenedor = Frame(ventana)
contenedor.pack(fill="both", expand=True)
contenedor.config(bg="lightblue")

# >>> CAMBIO VITAL AQUÍ: Configuramos el peso de las columnas
contenedor.grid_columnconfigure(0, weight=1) # Columna de relleno izquierda
contenedor.grid_columnconfigure(3, weight=1) # Columna de relleno derecha
# Las columnas 1 y 2 (donde está el contenido) tienen peso 0 por defecto.
# Esto centra el contenido (columnas 1 y 2) entre el relleno (columnas 0 y 3).
# <<< FIN DEL CAMBIO VITAL

lbl_titulo = Label(contenedor, text="Calculadora Simple", font=("Arial", 24), fg="lightblue",bg = "darkblue")
# Ajustamos el título para que ocupe las columnas de contenido más las de relleno para centrarse
lbl_titulo.grid(row=0, column=0, columnspan=4, pady=15) 

lbl_numero1= Label(contenedor, text="Número 1:", font=("Arial", 14),bg = "lightblue")
lbl_numero1.grid(row=1, column=1, pady=10,padx=(15, 5), sticky="e")

lbl_numero2= Label(contenedor, text="Número 2:", font=("Arial", 14),bg = "lightblue")
lbl_numero2.grid(row=2, column=1, pady=10,padx=(15, 5), sticky="e")

lbl_resultado= Label(contenedor, text="Resultado:", font=("Arial", 14),bg = "lightblue")
lbl_resultado.grid(row=4, column=1, pady=10,padx=(15, 5), sticky="e")

def sumar():
    val1 = float(txt_numero1.get())
    val2 = float(txt_numero2.get())
    resultado = val1 + val2
    print(resultado)

    txt_resultado.delete(0, "end")
    txt_resultado.insert("end", str(resultado))

btn_calcular = Button(contenedor, text="Calcular Suma", font=("Arial", 14),padx = 5,pady=5,fg="black", command=sumar) 
btn_calcular.grid(row=3, column=2,padx=10, pady=15) 

txt_numero1 = Entry(contenedor, font=("Arial", 14),fg = "red")
txt_numero1.grid(row=1, column=2, padx=(5, 15), sticky="ew")

txt_numero2 = Entry(contenedor,fg = "red", font=("Arial", 14))
txt_numero2.grid(row=2, column=2, padx=(5, 15), sticky="ew")

txt_resultado = Entry(contenedor,fg = "blue", font=("Arial", 14))
txt_resultado.grid(row=4, column=2, padx=(5, 15), sticky="ew")

contenedor.mainloop()