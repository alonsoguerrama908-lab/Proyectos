from PyQt5 import QtWidgets, uic
import math
from clases.Regresion_Lineal     import Regresion_Lineal
from clases.Integracion_Numerica import Integracion_Numerica
from clases.integracion_inversa  import Integracion_Inversa


class Programa4(object):
    def __init__(self, datos_x, datos_y):
        self.datos_x = datos_x
        self.datos_y = datos_y
        self.n = len(datos_x)

       
        self.b0  = 0.0
        self.b1  = 0.0
        self.rxy = 0.0
        self.r2  = 0.0

       
        self.tail_area = 0.0

        self.yk    = 0.0
        self.rango = 0.0
        self.upi   = 0.0
        self.lpi   = 0.0

    def calcular(self, xk: float):
    
        reg = Regresion_Lineal(self.datos_x, self.datos_y)
        reg.calcular()

        self.b0  = reg.b0
        self.b1  = reg.b1
        self.rxy = reg.rxy
        self.r2  = reg.r2

    
        dof   = self.n - 2
        t_val = self.rxy * math.sqrt(self.n - 2) / math.sqrt(1 - self.r2)

        integ = Integracion_Numerica(abs(t_val), dof)
        integ.calcular()
        p = integ.p                    

        self.tail_area = 1 - 2 * p

       
        self.yk = self.b0 + self.b1 * xk

      
        x     = self.datos_x
        y     = self.datos_y
        n     = self.n
        x_avg = sum(x) / n

        sum_res2 = sum(
            (y[i] - (self.b0 + self.b1 * x[i])) ** 2
            for i in range(n)
        )
        sigma = math.sqrt(sum_res2 / dof)

        sum_dx2 = sum((xi - x_avg) ** 2 for xi in x)

        inv = Integracion_Inversa(0.35, dof)
        inv.calcular()
        t_35 = inv.x                    

        factor = math.sqrt(1 + 1 / n + (xk - x_avg) ** 2 / sum_dx2)

        self.rango = t_35 * sigma * factor
        self.upi   = self.yk + self.rango
        self.lpi   = self.yk - self.rango