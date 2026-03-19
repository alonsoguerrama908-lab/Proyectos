from PyQt5 import QtWidgets
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from load.load_regresion_lineal import Load_Regresion_Lineal
from load.load_integracion       import Load_Integracion


class Load_Menu_Principal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Menú Principal")
        self.setFixedSize(300, 160)

        
        widget = QtWidgets.QWidget()
        self.setCentralWidget(widget)
        layout = QtWidgets.QVBoxLayout(widget)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(15)

        
        btn_regresion = QtWidgets.QPushButton("Regresión Lineal")
        btn_regresion.setFixedHeight(40)
        btn_regresion.clicked.connect(self.abrir_regresion)
        layout.addWidget(btn_regresion)

        
        btn_integracion = QtWidgets.QPushButton("Integración Numérica")
        btn_integracion.setFixedHeight(40)
        btn_integracion.clicked.connect(self.abrir_integracion)
        layout.addWidget(btn_integracion)

       
        self.setStyleSheet("""
            QMainWindow { background-color: #f5f6fa; }
            QPushButton {
                background-color: #2d89ef;
                color: white;
                border-radius: 6px;
                font-size: 11pt;
                font-weight: bold;
            }
            QPushButton:hover   { background-color: #1b6fd1; }
            QPushButton:pressed { background-color: #155bb5; }
        """)

    def abrir_regresion(self):
        self.ventana_reg = Load_Regresion_Lineal()
        self.ventana_reg.show()

    def abrir_integracion(self):
        self.ventana_int = Load_Integracion()
        self.ventana_int.show()



if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    menu = Load_Menu_Principal()
    menu.show()
    sys.exit(app.exec_())