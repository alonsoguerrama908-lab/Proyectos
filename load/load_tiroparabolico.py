from PyQt5 import QtWidgets, uic
from PyQt5.QtWidgets import QMessageBox
from clases.tiroparabolico import calcular_tiro_parabolico


class VentanaTiroParabolico(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/tiroparabolico.ui", self)
        self.setWindowTitle("Tiro Parabólico")
        self.show()

        # Botón Calcular -> pushButton
        self.pushButton.clicked.connect(self.calcular)

    def calcular(self):
        try:
            v0      = float(self.lineEdit.text())
            altura0 = float(self.lineEdit_2.text())
            angulo  = float(self.lineEdit_3.text())
        except ValueError:
            QMessageBox.warning(self, "Error", "Por favor ingresa valores numéricos válidos.")
            return

        try:
            res = calcular_tiro_parabolico(v0, altura0, angulo)
        except ValueError as e:
            QMessageBox.critical(self, "Error de cálculo", str(e))
            return

        # Mostrar resultados en los lineEdits de salida
        self.lineEdit_4.setText(f"{res['vf']:.4f} m/s")
        self.lineEdit_5.setText(f"{res['altura_max']:.4f} m")
        self.lineEdit_6.setText(f"{res['tiempo_caida']:.4f} s")
        self.lineEdit_7.setText(f"{res['alcance_max']:.4f} m")