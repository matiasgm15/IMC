import tkinter as tk
from tkinter import messagebox

def calcularIMC():
    Peso = float(txtPeso.get())
    Altura =float(txtAltura.get())
    imc = Peso/(Altura*Altura)
    messagebox.showinfo(
        title="informacion",
        message=f"su IMC es de: {imc}."

    )
    if imc < 18.5 :
        lblEstado.config(text="Estado: Peso bajo.")
    elif imc >= 18.5 and imc <= 24.9:
        lblEstado.config(text="Estado: peso normal.")
    elif imc >= 25.0 and imc <= 29.9: 
        lblEstado.config(text="Estado: sobrepeso")
    elif imc >= 30.0 and imc <= 34.9:
        lblEstado.config(text="Estado: obesidad 1")
    elif imc >= 35.0 and imc <= 39.9:
        lblEstado.config(text="Estado: obesidad 2")
    else:
        lblEstado.config(text="Estado: obesidad 3")

frmCalcular = tk.Tk()
frmCalcular.title = "Sistemas para calcular el IMC"
lblTitulo=tk.Label(
    frmCalcular, 
    text="Calculo del indice de Masa Corporal",
    font=("Arial",26,"bold") 
)
#Definir filas y columnas
# Columnas: 3, folas: 5
frmCalcular.rowconfigure(0, weight=1)# une dos filas
frmCalcular.rowconfigure(1, weight=1)
frmCalcular.rowconfigure(2, weight=1)
frmCalcular.rowconfigure(3, weight=1)
frmCalcular.rowconfigure(4, weight=1)

frmCalcular.columnconfigure(0,weight=3)
frmCalcular.columnconfigure(1,weight=3)
frmCalcular.columnconfigure(2,weight=3)
lblTitulo.grid(
    row=0, column=0,columnspan=3
)
lblPeso = tk.Label(frmCalcular,text="Peso")
lblPeso.grid(row=1,column=0)

txtPeso = tk.Entry(frmCalcular)
txtPeso.grid(row=1, column=1,columnspan=2)

lblAltura = tk.Label(frmCalcular,text="Altura")
lblAltura.grid(row=2,column=0)

txtAltura = tk.Entry(frmCalcular)
txtAltura.grid(row=2, column=1,columnspan=2)

btnEjecutar=tk.Button(frmCalcular,text="Calcular IMC", \
command=calcularIMC)
btnEjecutar.grid(row=3, column=2
)

lblEstado = tk.Label(frmCalcular, text="Estado")
lblEstado.grid(
    row=4,
    column=0,
    columnspan=3,
    padx=5,
    pady=5,
    sticky="W"
)

frmCalcular.mainloop()

