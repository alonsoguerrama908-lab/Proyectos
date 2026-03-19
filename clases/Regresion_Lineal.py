import math


class Regresion_Lineal(object):
    def __init__(self):
        self.datos_x = []
        self.datos_y = []
        self.n       = 0
        self.xk      = 0.0

        self.beta0 = 0.0
        self.beta1 = 0.0
        self.r_xy  = 0.0
        self.r2    = 0.0
        self.yk    = 0.0

    def leerDatos(self, lista_x, lista_y, xk):
        self.datos_x = [float(v) for v in lista_x]
        self.datos_y = [float(v) for v in lista_y]
        self.n       = len(self.datos_x)
        self.xk      = float(xk)

    def realizarCalculo(self):
        n = self.n
        x = self.datos_x
        y = self.datos_y

        suma_x  = sum(x)
        suma_y  = sum(y)
        suma_x2 = sum(xi ** 2 for xi in x)
        suma_y2 = sum(yi ** 2 for yi in y)
        suma_xy = sum(x[i] * y[i] for i in range(n))

        x_avg = suma_x / n
        y_avg = suma_y / n

        # Beta 1
        den_b1 = suma_x2 - n * (x_avg ** 2)
        self.beta1 = (suma_xy - n * x_avg * y_avg) / den_b1 if den_b1 != 0 else 0.0

        # Beta 0
        self.beta0 = y_avg - self.beta1 * x_avg

        # Correlación
        num_r = n * suma_xy - suma_x * suma_y
        den_r = math.sqrt(
            (n * suma_x2 - suma_x ** 2) *
            (n * suma_y2 - suma_y ** 2)
        )
        self.r_xy = num_r / den_r if den_r != 0 else 0.0
        self.r2   = self.r_xy * self.r_xy

        # Predicción
        self.yk = self.beta0 + self.beta1 * self.xk

    def mostrarResultado(self):
        print("=== REGRESIÓN LINEAL ===")
        print(f"Beta0  = {self.beta0:.4f}")
        print(f"Beta1  = {self.beta1:.4f}")
        print(f"r_xy   = {self.r_xy:.4f}")
        print(f"r2     = {self.r2:.4f}")
        print(f"yk     = {self.yk:.4f}")

    def obtenerResultados(self):
        return {
            "beta0": self.beta0,
            "beta1": self.beta1,
            "r_xy":  self.r_xy,
            "r2":    self.r2,
            "yk":    self.yk,
        }
