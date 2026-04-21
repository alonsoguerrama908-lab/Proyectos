from PyQt5 import QtWidgets, uic
from clases.programa4 import Programa4


DATOS = {
    "tamanoEstimado": [130, 650,  99, 150, 128, 302,  95,  945, 368,  961],
    "realAgregado":   [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601],
    "tiempoReal":     [15.0, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2],
}

VALOR_K = 386

ESPERADOS = {
    1: {
        "rxy":       0.954496574,
        "r2":        0.91106371,
        "tail_area": 1.77517e-05,
        "b0":        -22.55253275,
        "b1":        1.727932426,
        "yk":        644.4293838,
        "rango":     230.0017197,
        "upi":       874.4311035,
        "lpi":       414.427664,
    },
    2: {
        "rxy":       0.933306898,
        "r2":        0.871061766,
        "tail_area": 7.98203e-05,
        "b0":        -4.038881575,
        "b1":        0.16812665,
        "yk":        60.85800528,
        "rango":     27.55764748,
        "upi":       88.41565276,
        "lpi":       33.3003578,
    },
}

CASOS = {
    1: ("tamanoEstimado", "realAgregado"),
    2: ("tamanoEstimado", "tiempoReal"),
}


class VentanaPrograma4(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/programa4.ui", self)
        self._conectarBotones()
        self.show()

    def _conectarBotones(self):
        self.pushButton.clicked.connect(lambda: self.ejecutarCaso(1))
        self.pushButton_2.clicked.connect(lambda: self.ejecutarCaso(2))

    def ejecutarCaso(self, numeroCaso: int):
        claveX, claveY = CASOS[numeroCaso]
        datosX = DATOS[claveX]
        datosY = DATOS[claveY]

        calculo = Programa4(datosX, datosY)
        calculo.calcular(VALOR_K)

        self._mostrarResultados(calculo, numeroCaso)

    def _mostrarResultados(self, calculo: Programa4, numeroCaso: int):
        self._mostrarCalculados(calculo)

    def _mostrarCalculados(self, calculo: Programa4):
        campos = [
            (self.lineEdit,   calculo.rxy),
            (self.lineEdit_2, calculo.r2),
            (self.lineEdit_8, calculo.tail_area),
            (self.lineEdit_7, calculo.b0),
            (self.lineEdit_6, calculo.b1),
            (self.lineEdit_3, calculo.yk),
            (self.lineEdit_4, calculo.rango),
            (self.lineEdit_5, calculo.upi),
            (self.lineEdit_9, calculo.lpi),
        ]
        for widget, valor in campos:
            widget.setText(str(round(valor, 9)))
