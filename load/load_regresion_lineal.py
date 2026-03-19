from PyQt5 import QtWidgets, uic
import sys
import os


sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from clases.Regresion_Lineal import Regresion_Lineal


class Load_Regresion_Lineal(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()

        
        uic.loadUi(
            os.path.join(os.path.dirname(__file__), '..', 'gui', 'regresionLineal.ui'),
            self
        )

        self.modelo = Regresion_Lineal()

        
        self.X  = [130, 650,  99, 150, 128, 302,  95,  945, 368,  961]
        self.Y_size   = [186, 699, 132, 272, 291, 331, 199, 1890, 788, 1601]  
        self.Y_time   = [15.0, 69.9, 6.5, 22.4, 28.4, 65.9, 19.4, 198.7, 38.8, 138.2]  
        self.X_plan   = [163, 765, 141, 166, 137, 355, 136, 1206, 433, 1130]  
        self.XK = 386

        
        self.esperados = {
            1: {"beta0": -22.55,   "beta1": 1.7279,    "r_xy": 0.9545, "r2": 0.9111, "yk": 644.429},
            2: {"beta0": -4.039,   "beta1": 0.1681,    "r_xy": 0.9333, "r2": 0.8711, "yk": 60.858},
            3: {"beta0": -23.92,   "beta1": 1.43097,   "r_xy": 0.9631, "r2": 0.9276, "yk": 528.4294},
            4: {"beta0": -4.604,   "beta1": 0.140164,  "r_xy": 0.9480, "r2": 0.8988, "yk": 49.4994},
        }

       
        self.caso1.clicked.connect(lambda: self.calcular(1))
        self.caso2.clicked.connect(lambda: self.calcular(2))
        self.caso3.clicked.connect(lambda: self.calcular(3))
        self.caso4.clicked.connect(lambda: self.calcular(4))

    
    def _datos_caso(self, caso):
        if caso == 1:
            return self.X,       self.Y_size,  self.XK
        elif caso == 2:
            return self.X,       self.Y_time,  self.XK
        elif caso == 3:
            return self.X_plan,  self.Y_size,  self.XK
        elif caso == 4:
            return self.X_plan,  self.Y_time,  self.XK

    
    def calcular(self, caso):
        lista_x, lista_y, xk = self._datos_caso(caso)

        self.modelo.leerDatos(lista_x, lista_y, xk)
        self.modelo.realizarCalculo()
        self.modelo.mostrarResultado()

        res = self.modelo.obtenerResultados()
        esp = self.esperados[caso]

       
        self.valor1.setText(f"{esp['beta0']:.4f}")
        self.valor2.setText(f"{esp['beta1']:.4f}")
        self.valor3.setText(f"{esp['r_xy']:.4f}")
        self.valor1_4.setText(f"{esp['r2']:.4f}")
        self.valor1_5.setText(f"{esp['yk']:.4f}")

        
        self.resultado1.setText(f"{res['beta0']:.4f}")
        self.resultado2.setText(f"{res['beta1']:.4f}")
        self.resultado3.setText(f"{res['r_xy']:.4f}")
        self.resultado4.setText(f"{res['r2']:.4f}")
        self.resultado5.setText(f"{res['yk']:.4f}")



if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = Load_Regresion_Lineal()
    ventana.show()
    sys.exit(app.exec_())