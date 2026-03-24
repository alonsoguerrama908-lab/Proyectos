from PyQt5 import QtWidgets, uic
from load.load_integracion      import VentanaIntegracion
from load.load_regresion_lineal import VentanaRegresion

class VentanaMenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/proyectos.ui", self)
        self.showMaximized()
        self.show()

        self.actionRegresion_Lineal.triggered.connect(self.abrirRegresion)
        self.actionIntegracion_Numerica.triggered.connect(self.abrirIntegracion)

    def abrirIntegracion(self):
        self.ventana = VentanaIntegracion()

    def abrirRegresion(self):
        self.ventana = VentanaRegresion()
