from PyQt5 import QtWidgets, uic
import sys
from load import load_menu_principal
from load.load_integracion      import VentanaIntegracion
from load.load_regresion_lineal import VentanaRegresion
from PyQt5.QtWidgets import QApplication, QDialog

def main():
    app = QtWidgets.QApplication(sys.argv)
    ventana = load_menu_principal.VentanaMenuPrincipal()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()