import math


class Integracion_Numerica(object):
    def __init__(self):
        self.x       = 0.0
        self.dof     = 0
        self.E       = 0.00001
        self.p       = 0.0
        self.num_seg = 0

    def leerDatos(self, x, dof, error=0.00001):
        self.x   = float(x)
        self.dof = int(dof)
        self.E   = float(error)

    def _gamma(self, n):
        if abs(n - 1.0) < 1e-10:
            return 1.0
        if abs(n - 0.5) < 1e-10:
            return math.sqrt(math.pi)
        return (n - 1) * self._gamma(n - 1)

    def _f_t(self, t):
        dof = self.dof
        num  = self._gamma((dof + 1) / 2.0)
        den  = math.sqrt(dof * math.pi) * self._gamma(dof / 2.0)
        base = 1.0 + (t ** 2) / dof
        exp  = -((dof + 1) / 2.0)
        return (num / den) * (base ** exp)

    def _simpson(self, num_seg):
        W     = self.x / num_seg
        total = self._f_t(0)

        for i in range(1, num_seg, 2):        
            total += 4 * self._f_t(i * W)

        for i in range(2, num_seg - 1, 2):    
            total += 2 * self._f_t(i * W)

        total += self._f_t(self.x)
        return (W / 3.0) * total

    def realizarCalculo(self):
        num_seg  = 10
        p_actual = self._simpson(num_seg)

        while True:
            num_seg *= 2
            p_nuevo  = self._simpson(num_seg)
            if abs(p_nuevo - p_actual) < self.E:
                break
            p_actual = p_nuevo

        self.p       = p_nuevo
        self.num_seg = num_seg

    def mostrarResultado(self):
        print("=== INTEGRACIÓN NUMÉRICA ===")
        print(f"x   = {self.x}")
        print(f"dof = {self.dof}")
        print(f"p   = {self.p:.5f}")

    def obtenerResultados(self):
        return {
            "p":       self.p,
            "num_seg": self.num_seg,
        }