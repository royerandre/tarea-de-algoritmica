from tkinter import Tk, Frame, Label, Button, Entry, StringVar, DISABLED, NORMAL, Radiobutton

class CalculadoraApp:
    
    NOTA_APROBACION = 13.50
    PONDERACIONES = {
        "1x2x3": {'U1': 1, 'U2': 2, 'U3': 3, 'SUMA': 6},
        "2x2x1": {'U1': 2, 'U2': 2, 'U3': 1, 'SUMA': 5},
        "1x2x2": {'U1': 1, 'U2': 2, 'U3': 2, 'SUMA': 5}
    }
    
    WIDGET_BG = "#ffffff" 
    FRAME_BG = "#eaf2f8" 

    def __init__(self, ventana):
        
        self.ventana = ventana
        ventana.title("Calculadora UAC - Nota de Aprobación")
        ventana.geometry("500x520")
        ventana.resizable(False, False)
        ventana.iconbitmap("C:\\Users\\ANDRE\\Desktop\\tarea de algoritmica\\calculadora.ico")

        self.PESOS_ACTUALES = {}
        self.var_formato_seleccionado = StringVar(ventana, value="")
        
        self.contenedor = Frame(ventana, bg=self.FRAME_BG)
        self.contenedor.pack(fill="both", expand=True, padx=20, pady=20)
        self.contenedor.grid_columnconfigure(0, weight=1)
        self.contenedor.grid_columnconfigure(3, weight=1)

        self._crear_widgets()
        self._deshabilitar_calculo()

    def _deshabilitar_calculo(self):
        self.btn_predecir.config(state=DISABLED)
        self.btn_calcular.config(state=DISABLED)

    def _crear_widgets(self):
        
        lbl_titulo = Label(self.contenedor, text="CALCULADORA UAC", font=("Arial", 16, "bold"), bg=self.FRAME_BG, fg="#1e4e79")
        lbl_titulo.grid(row=0, column=1, columnspan=2, pady=10)

        Label(self.contenedor, text="SELECCIONE EL FORMATO:", font=("Arial", 12, "bold"), bg=self.WIDGET_BG).grid(row=1, column=1, columnspan=2, pady=(10, 5), sticky="w")
        Radiobutton(self.contenedor, text="1x2x3", variable=self.var_formato_seleccionado, value="1x2x3", command=self.cambiar_formato, bg=self.WIDGET_BG).grid(row=2, column=1, sticky="w")
        Radiobutton(self.contenedor, text="2x2x1", variable=self.var_formato_seleccionado, value="2x2x1", command=self.cambiar_formato, bg=self.WIDGET_BG).grid(row=3, column=1, sticky="w")
        Radiobutton(self.contenedor, text="1x2x2", variable=self.var_formato_seleccionado, value="1x2x2", command=self.cambiar_formato, bg=self.WIDGET_BG).grid(row=4, column=1, sticky="w")

        Label(self.contenedor, text="INGRESE SUS NOTAS:", font=("Arial", 12, "bold"), bg=self.WIDGET_BG).grid(row=5, column=1, columnspan=2, pady=(10, 5), sticky="w")

        Label(self.contenedor, text="Nota 1:", font=("Arial", 12), bg=self.WIDGET_BG).grid(row=6, column=1, sticky="e", padx=(10, 5))
        self.txt_n1 = Entry(self.contenedor, width=10, font=("Arial", 12))
        self.txt_n1.grid(row=6, column=2, sticky="ew")

        Label(self.contenedor, text="Nota 2:", font=("Arial", 12), bg=self.WIDGET_BG).grid(row=7, column=1, sticky="e", padx=(10, 5))
        self.txt_n2 = Entry(self.contenedor, width=10, font=("Arial", 12))
        self.txt_n2.grid(row=7, column=2, sticky="ew")

        Label(self.contenedor, text="Nota 3:", font=("Arial", 12), bg=self.WIDGET_BG).grid(row=8, column=1, sticky="e", padx=(10, 5))
        self.txt_n3 = Entry(self.contenedor, width=10, font=("Arial", 12))
        self.txt_n3.grid(row=8, column=2, sticky="ew")

        self.btn_predecir = Button(self.contenedor, text="PREDECIR", font=("Arial", 12), bg="#1e4e79", fg="white", command=self.predecir_nota_final)
        self.btn_predecir.grid(row=9, column=1, pady=(15, 5), padx=5, sticky="ew")

        Label(self.contenedor, text="Nota Mínima U3:", font=("Arial", 12), bg=self.WIDGET_BG).grid(row=10, column=1, sticky="e", padx=(10, 5))
        self.txt_prediccion = Entry(self.contenedor, font=("Arial", 14), fg="red")
        self.txt_prediccion.grid(row=10, column=2, sticky="ew")

        self.btn_calcular = Button(self.contenedor, text="CALCULAR", font=("Arial", 12), bg="#2a669a", fg="white", command=self.calcular_promedio_actual)
        self.btn_calcular.grid(row=11, column=1, pady=(15, 5), padx=5, sticky="ew")

        Label(self.contenedor, text="Promedio Obtenido:", font=("Arial", 12), bg=self.WIDGET_BG).grid(row=12, column=1, sticky="e", padx=(10, 5))
        self.txt_promedio = Entry(self.contenedor, font=("Arial", 14), fg="blue")
        self.txt_promedio.grid(row=12, column=2, sticky="ew")

    def _obtener_notas(self):
        
        nota_u1_str = self.txt_n1.get().strip()
        nota_u2_str = self.txt_n2.get().strip()
        nota_u3_str = self.txt_n3.get().strip()
        
        n1 = float(nota_u1_str) if nota_u1_str else 0.0
        n2 = float(nota_u2_str) if nota_u2_str else 0.0
        n3 = float(nota_u3_str) if nota_u3_str else 0.0
        
        if n1 > 20.0 or n2 > 20.0 or n3 > 20.0 or n1 < 0 or n2 < 0 or n3 < 0:
            return "Nota Invalida", "Nota Invalida", "Nota Invalida"
            
        return n1, n2, n3

    def cambiar_formato(self):
        formato = self.var_formato_seleccionado.get()
        
        if formato in self.PONDERACIONES:
            self.PESOS_ACTUALES = self.PONDERACIONES[formato] 
            self.btn_predecir.config(state=NORMAL)
            self.btn_calcular.config(state=NORMAL)
        else:
            self._deshabilitar_calculo()

    def predecir_nota_final(self):

        if not self.PESOS_ACTUALES:
            self.txt_prediccion.delete(0, "end")
            self.txt_prediccion.insert("end", "ERROR: Elija Formato")
            return

        n1, n2, n3 = self._obtener_notas()

        if n1 == "Nota Invalida":
            self.txt_prediccion.delete(0, "end")
            self.txt_prediccion.insert("end", "ERROR: Max/Min 0-20")
            self.btn_calcular.config(state=DISABLED)
            return

        suma_ponderada_requerida = self.NOTA_APROBACION * self.PESOS_ACTUALES['SUMA']
        puntos_ganados = (n1 * self.PESOS_ACTUALES['U1']) + (n2 * self.PESOS_ACTUALES['U2'])
        puntos_faltantes = suma_ponderada_requerida - puntos_ganados
        
        if self.PESOS_ACTUALES['U3'] == 0:
            nota_requerida_u3 = 999 
        else:
            nota_requerida_u3 = puntos_faltantes / self.PESOS_ACTUALES['U3']
        
        self.txt_prediccion.delete(0, "end")
        self.txt_promedio.delete(0, "end")

        if nota_requerida_u3 <= 0:
            self.txt_prediccion.insert("end", "¡Ya Aprobaste!")
            self.btn_calcular.config(state=NORMAL)
        elif nota_requerida_u3 > 20:
            self.txt_prediccion.insert("end", f"IMPOSIBLE ({round(nota_requerida_u3, 2)})") 
            self.btn_calcular.config(state=DISABLED) 
        else:
            self.txt_prediccion.insert("end", f"{round(nota_requerida_u3, 2)}")
            self.btn_calcular.config(state=NORMAL)


    def calcular_promedio_actual(self):
        
        if not self.PESOS_ACTUALES:
            self.txt_promedio.delete(0, "end")
            self.txt_promedio.insert("end", "ERROR: Elija Formato")
            return
            
        n1, n2, n3 = self._obtener_notas()

        if n1 == "Nota Invalida":
            self.txt_promedio.delete(0, "end")
            self.txt_promedio.insert("end", "ERROR: Max/Min 0-20")
            return
            
        if self.txt_n1.get().strip() == "" or self.txt_n2.get().strip() == "" or self.txt_n3.get().strip() == "":
            self.txt_promedio.delete(0, "end")
            self.txt_promedio.insert("end", "ERROR: Ingrese 3 notas")
            return
        
        suma_ponderada = (n1 * self.PESOS_ACTUALES['U1']) + \
                         (n2 * self.PESOS_ACTUALES['U2']) + \
                         (n3 * self.PESOS_ACTUALES['U3'])

        promedio_final = suma_ponderada / self.PESOS_ACTUALES['SUMA']

        self.txt_prediccion.delete(0, "end")
        self.txt_promedio.delete(0, "end")
        self.txt_promedio.insert("end", f"{round(promedio_final, 2)}")

if __name__ == "__main__":
    ventana = Tk()
    app = CalculadoraApp(ventana)
    ventana.mainloop()