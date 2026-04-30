from PyQt5 import QtWidgets, uic
from load.load_integracion         import VentanaIntegracion
from load.load_regresion_lineal    import VentanaRegresion
from load.load_integracioninversa  import VentanaIntegracionInversa
from load.load_programa4           import VentanaPrograma4
from load.load_lagrange            import VentanaLagrangeNewton    
from load.load_tiroparabolico      import VentanaTiroParabolico    


class VentanaMenuPrincipal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("gui/proyectos.ui", self)
        self.showMaximized()
        self.show()

        
        self.actionRegresion_Lineal.triggered.connect(self.abrirRegresion)
        self.actionIntegracion_Numerica.triggered.connect(self.abrirIntegracion)
        self.actionINTEGRACION_INVERSA.triggered.connect(self.abrirIntegracionInversa)
        self.actionPROGRAMA_4.triggered.connect(self.abrirPrograma4)
        self.actionlagrangenewton.triggered.connect(self.abrirLagrangeNewton)
        self.actiontiroparabolico.triggered.connect(self.abrirTiroParabolico)

    def abrirIntegracion(self):
        self.ventana = VentanaIntegracion()

    def abrirRegresion(self):
        self.ventana = VentanaRegresion()

    def abrirIntegracionInversa(self):
        self.ventana = VentanaIntegracionInversa()

    def abrirPrograma4(self):
        self.ventana = VentanaPrograma4()

    def abrirLagrangeNewton(self):
        self.ventana = VentanaLagrangeNewton()

    def abrirTiroParabolico(self):
        self.ventana = VentanaTiroParabolico()