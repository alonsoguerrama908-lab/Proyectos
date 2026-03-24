import math

class Integracion_Numerica(object):
    def __init__(self, x, dof):
        self.x = x
        self.dof = dof
        self.p = 0.0

    def gamma(self, n):
        if n == 1.0:
            return 1.0
        elif n == 0.5:
            return math.sqrt(math.pi)
        else:
            return (n - 1) * self.gamma(n - 1)

    def funcionT(self, t):
        dof = self.dof
        numerador   = self.gamma((dof + 1) / 2)
        denominador = math.sqrt(dof * math.pi) * self.gamma(dof / 2)
        base        = 1 + (t ** 2) / dof
        exponente   = -(dof + 1) / 2
        return (numerador / denominador) * (base ** exponente)

    def simpsonIntegral(self, num_seg):
        W    = self.x / num_seg
        suma = self.funcionT(0)
        for i in range(1, num_seg, 2):          
            suma += 4 * self.funcionT(i * W)
        for i in range(2, num_seg - 1, 2):      
            suma += 2 * self.funcionT(i * W)
        suma += self.funcionT(self.x)
        return (W / 3) * suma

    def calcular(self):
        E               = 0.00001
        num_seg         = 10
        resultado_ant   = self.simpsonIntegral(num_seg)
        num_seg        *= 2
        resultado_nuevo = self.simpsonIntegral(num_seg)

        while abs(resultado_nuevo - resultado_ant) > E:
            resultado_ant   = resultado_nuevo
            num_seg        *= 2
            resultado_nuevo = self.simpsonIntegral(num_seg)

        self.p = resultado_nuevo