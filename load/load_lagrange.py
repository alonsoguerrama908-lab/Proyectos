from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from clases.lagrange import interpolacion_lagrange
from clases.newton import interpolacion_newton



X_DATOS = [2020, 2022, 2024, 2026]
Y_DATOS = [45.2, 52.8, 61.5, 70.3]
X_INTERP = 2025  


class VentanaLagrangeNewton(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/lagrangenewton.ui", self)
        self.setWindowTitle("Interpolación: Lagrange y Newton")
        self.show()

       
        self.pushButton.clicked.connect(self.calcular_lagrange)
        self.pushButton_2.clicked.connect(self.calcular_newton)

    def calcular_lagrange(self):
        try:
            x_val = float(self.lineEdit.text()) if self.lineEdit.text().strip() else X_INTERP
        except ValueError:
            QMessageBox.warning(self, "Error", "Ingresa un valor numérico válido para X.")
            return

        resultado, pasos = interpolacion_lagrange(X_DATOS, Y_DATOS, x_val)

        msg = QMessageBox(self)
        msg.setWindowTitle("Resultado - Lagrange")
        msg.setText(f"P({x_val}) = {resultado:.4f}")
        msg.setDetailedText(pasos)
        msg.exec_()

    def calcular_newton(self):
        try:
            x_val = float(self.lineEdit.text()) if self.lineEdit.text().strip() else X_INTERP
        except ValueError:
            QMessageBox.warning(self, "Error", "Ingresa un valor numérico válido para X.")
            return

        resultado, pasos = interpolacion_newton(X_DATOS, Y_DATOS, x_val)

        msg = QMessageBox(self)
        msg.setWindowTitle("Resultado - Newton Diferencias Divididas")
        msg.setText(f"P({x_val}) = {resultado:.4f}")
        msg.setDetailedText(pasos)
        msg.exec_()
