import math

class Regresion_Lineal(object):
    def __init__(self, datos_x, datos_y):
        self.datos_x = datos_x
        self.datos_y = datos_y
        self.n   = len(datos_x)
        self.b0  = 0.0
        self.b1  = 0.0
        self.rxy = 0.0
        self.r2  = 0.0

    def calcular(self):
        n   = self.n
        x   = self.datos_x
        y   = self.datos_y

        sum_x  = sum(x)
        sum_y  = sum(y)
        sum_x2 = sum(xi ** 2 for xi in x)
        sum_y2 = sum(yi ** 2 for yi in y)
        sum_xy = sum(x[i] * y[i] for i in range(n))

        x_avg = sum_x / n
        y_avg = sum_y / n

       
        self.b1 = (sum_xy - n * x_avg * y_avg) / (sum_x2 - n * (x_avg ** 2))

        
        self.b0 = y_avg - self.b1 * x_avg

        
        num_r   = n * sum_xy - sum_x * sum_y
        den_r   = math.sqrt((n * sum_x2 - sum_x ** 2) * (n * sum_y2 - sum_y ** 2))
        self.rxy = num_r / den_r

        
        self.r2 = self.rxy * self.rxy

    def predecir(self, xk):
        return self.b0 + self.b1 * xk
