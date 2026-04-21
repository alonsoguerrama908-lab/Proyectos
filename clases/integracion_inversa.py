import math


class Integracion_Inversa(object):
    def __init__(self, p: float, dof: int):
        self.p = p
        self.dof = dof
        self.x = 0.0

    def _funcion_t(self, t_val: float, dof: int) -> float:
        num = math.gamma((dof + 1) / 2)
        den = math.sqrt(dof * math.pi) * math.gamma(dof / 2)
        base = 1 + (t_val ** 2) / dof
        exp = -((dof + 1) / 2)
        return (num / den) * (base ** exp)

    def _integrar(self, limite_sup: float, n: int = 1000) -> float:
        if limite_sup == 0.0:
            return 0.0

        if n % 2 != 0:
            n += 1

        h = limite_sup / n
        suma = self._funcion_t(0.0, self.dof) + self._funcion_t(limite_sup, self.dof)

        for i in range(1, n):
            t_val = i * h
            coef = 4 if i % 2 != 0 else 2
            suma += coef * self._funcion_t(t_val, self.dof)

        return (h / 3) * suma

    def calcular(self):
        TOLERANCIA = 1e-8

        izquierda = 0.0
        derecha = 10.0

        while (derecha - izquierda) > TOLERANCIA:
            medio = (izquierda + derecha) / 2
            integral = self._integrar(medio)

            if integral < self.p:
                izquierda = medio
            else:
                derecha = medio

        self.x = (izquierda + derecha) / 2
        return self.x