from PyQt5 import QtWidgets, uic
from clases.integracion_inversa import Integracion_Inversa

DECIMALES = 5


class VentanaIntegracionInversa(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/interfazprograma3.ui", self)
        self._conectarBotones()
        self.show()

    def _conectarBotones(self):
        self.pushButton.clicked.connect(self._calcular)

    def _obtenerEntradas(self):
        p   = float(self.lineEdit.text())
        dof = int(self.lineEdit_2.text())
        return p, dof

    def _calcular(self):
        p, dof = self._obtenerEntradas()

        ejercicio = Integracion_Inversa(p, dof)
        ejercicio.calcular()

        self._mostrarResultado(ejercicio.x)

    def _mostrarResultado(self, resultado: float):
        self.lineEdit_3.setText(str(round(resultado, DECIMALES)))


    