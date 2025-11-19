from tkinter import Tk,Frame,Label,Button,Entry

ventana = Tk()
ventana.geometry("640x320")
ventana.title("Mi primera app")
ventana.iconbitmap("C:\\Users\\ANDRE\\Desktop\\tarea de algoritmica\\calculadora.ico")
ventana.resizable(False,False)

contenedor = Frame(ventana)
contenedor.pack(fill="both", expand=True)
contenedor.config(bg="#f4f6f6")

contenedor.grid_columnconfigure(0, weight=1) 
contenedor.grid_columnconfigure(3, weight=1) 

lbl_titulo = Label(contenedor, text="PROGRAMA QUE SUMA DOS NÚMEROS", font=("Times New Roman", 16), fg="#21682c",bg = "#f4f6f6")
lbl_titulo.grid(row=0, column=0, columnspan=4, pady=15)

lbl_numero1= Label(contenedor, text="Ingrese el primer número:", font=("Arial", 14),bg = "#f4f6f6")
lbl_numero1.grid(row=1, column=1, pady=10,padx=(15, 5), sticky="e")

lbl_numero2= Label(contenedor, text="Ingrese el segundo número:", font=("Arial", 14),bg = "#f4f6f6")
lbl_numero2.grid(row=2, column=1, pady=10,padx=(15, 5), sticky="e")

lbl_resultado= Label(contenedor, text="Resultado:", font=("Arial", 14),bg = "#f4f6f6")
lbl_resultado.grid(row=4, column=1, pady=10,padx=(15, 5), sticky="e")

def sumar():
    val1 = int(txt_numero1.get())
    val2 = int(txt_numero2.get())
    resultado = val1 + val2
    print(resultado)

    txt_resultado.delete(0, "end")
    txt_resultado.insert("end", str(resultado))

btn_calcular = Button(contenedor, text="Calcular Suma", padx=5,pady=5, bg="purple", fg="#ffffff", command=sumar) 
btn_calcular.grid(row=3, column=2,padx=10, pady=15) 

txt_numero1 = Entry(contenedor, fg="red", font=("Arial Bold", 14))
txt_numero1.grid(row=1, column=2, padx=(5, 15), sticky="ew")

txt_numero2 = Entry(contenedor, fg="red", font=("Arial Bold", 14))
txt_numero2.grid(row=2, column=2, padx=(5, 15), sticky="ew")

txt_resultado = Entry(contenedor, fg="blue", font=("Arial Bold", 14))
txt_resultado.grid(row=4, column=2, padx=(5, 15), sticky="ew")

contenedor.mainloop()