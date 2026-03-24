from PyQt5 import QtWidgets, uic
from clases.Integracion_Numerica import Integracion_Numerica

DECIMALES = 5

class VentanaIntegracion(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/interfazprograma2.ui", self)
        self._conectarBotones()
        self.show()

    def _conectarBotones(self):
        self.pushButton.clicked.connect(self._calcular)

    def _obtenerEntradas(self):
        valorX = float(self.lineEdit.text())
        gradosLibertad = int(self.lineEdit_2.text())
        return valorX, gradosLibertad

    def _calcular(self):
        valorX, gradosLibertad = self._obtenerEntradas()

        ejercicio = Integracion_Numerica(valorX, gradosLibertad)
        ejercicio.calcular()

        self._mostrarResultado(ejercicio.p)

    def _mostrarResultado(self, resultado: float):
        self.lineEdit_3.setText(str(round(resultado, DECIMALES)))


