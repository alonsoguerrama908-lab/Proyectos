from PyQt5 import QtWidgets, uic
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from clases.Integracion_Numerica import Integracion_Numerica


class Load_Integracion(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()

       
        uic.loadUi(
            os.path.join(os.path.dirname(__file__), '..', 'gui', 'interfazprograma2.ui'),
            self
        )

        self.modelo = Integracion_Numerica()

        
        self.pushButton.clicked.connect(self.calcular)

    def calcular(self):
        try:
            x   = float(self.lineEdit.text())
            dof = int(self.lineEdit_2.text())

            self.modelo.leerDatos(x, dof)
            self.modelo.realizarCalculo()
            self.modelo.mostrarResultado()

            res = self.modelo.obtenerResultados()

           
            self.lineEdit_3.setText(f"{res['p']:.5f}")

        except ValueError:
            QtWidgets.QMessageBox.warning(self, "Error", "Ingresa valores numéricos válidos.")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = Load_Integracion()
    ventana.show()
    sys.exit(app.exec_())
