from load.load_ventana_calculadora import VentanaCalculadora
from PyQt5 import QtWidgets
from load.load_menu_principal import MenuPrincipal

#para poder cargar y salir de la ventana
import sys

def main():
    app = QtWidgets.QApplication(sys.argv)
    ventana = MenuPrincipal()
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    main()