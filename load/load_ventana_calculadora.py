from PyQt5 import QtWidgets,uic
from clases.calculadora import Calculadora

class VentanaCalculadora(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        #indicar la ventana a la que se esta llamando
        uic.loadUi("gui/ventana_calculadora.ui", self)
        #mostrar ventana
        self.show()
        #cuando se da click en el botón llamará al método botón
        self.boton_sumar.clicked.connect(self.botonSumarClick)
        
    def botonSumarClick (self):
        #extraer los valores y guardarlos en num1 y num2
        num1 = int(self.edit_numero1.text())
        num2 = int(self.edit_numero2.text())
        
        #crear objeto de la clase calculadora y pasarle los valores como parámetro
        cal = Calculadora(num1,num2)
        
        #Llamar al método para sumar
        cal.CalcularSuma()
        
        #Mostrar ek resultado en la etiqueta de la interfaz
        self.label_resultado.setText(str(cal.resultado))