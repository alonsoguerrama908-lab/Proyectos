from PyQt5 import QtWidgets, uic
from clases.Regresion_Lineal import Regresion_Lineal


DATOS = {
    "tamanoEstimado": [130, 650,  99, 150, 128, 302,  95,  945, 368,  961],
    "planAgregado":   [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130],
    "realAgregado":   [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601],
    "tiempoReal":     [15.0, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2],
}

VALOR_K = 386

ESPERADOS = {
    1: {"b0": -22.55,   "b1": 1.7279,   "rxy": 0.9545, "r2": 0.9111, "yk": 644.429},
    2: {"b0": -4.039,   "b1": 0.1681,   "rxy": 0.9333, "r2": 0.8711, "yk": 60.858},
    3: {"b0": -23.92,   "b1": 1.43097,  "rxy": 0.9631, "r2": 0.9276, "yk": 528.4294},
    4: {"b0": -4.604,   "b1": 0.140164, "rxy": 0.9480, "r2": 0.8988, "yk": 49.4994},
}

CASOS = {
    1: ("tamanoEstimado", "realAgregado"),
    2: ("tamanoEstimado", "tiempoReal"),
    3: ("planAgregado",   "realAgregado"),
    4: ("planAgregado",   "tiempoReal"),
}



class VentanaRegresion(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/regresionLineal.ui", self)
        self._conectarBotones()
        self.show()


    def _conectarBotones(self):
        botones = {
            self.caso1: 1,
            self.caso2: 2,
            self.caso3: 3,
            self.caso4: 4,
        }
        for boton, caso in botones.items():
            boton.clicked.connect(lambda _, c=caso: self.ejecutarCaso(c))


    def ejecutarCaso(self, numeroCaso: int):
        claveX, claveY = CASOS[numeroCaso]
        datosX = DATOS[claveX]
        datosY = DATOS[claveY]

        calculo = Regresion_Lineal(datosX, datosY)
        calculo.calcular()
        yk = calculo.predecir(VALOR_K)

        self._mostrarResultados(calculo, yk, numeroCaso)

    def _mostrarResultados(self, calculo, yk: float, numeroCaso: int):
        self._mostrarCalculados(calculo, yk)
        self._mostrarEsperados(numeroCaso)

    def _mostrarCalculados(self, calculo, yk: float):
        campos = [
            (self.resultado1, calculo.b0),
            (self.resultado2, calculo.b1),
            (self.resultado3, calculo.rxy),
            (self.resultado4, calculo.r2),
            (self.resultado5, yk),
        ]
        for widget, valor in campos:
            widget.setText(str(round(valor, 4)))

    def _mostrarEsperados(self, numeroCaso: int):
        datos = ESPERADOS[numeroCaso]
        pares = zip(
            [self.valor1, self.valor2, self.valor3, self.valor1_4, self.valor1_5],
            ["b0", "b1", "rxy", "r2", "yk"],
        )
        for widget, clave in pares:
            widget.setText(str(datos[clave]))
