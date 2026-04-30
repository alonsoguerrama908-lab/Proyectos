import math

def calcular_tiro_parabolico(v0, altura0, angulo_grados):
    """
    Calcula los parámetros de tiro parabólico.
    v0         : velocidad inicial (m/s)
    altura0    : altura inicial (m)
    angulo_grados: ángulo de salida en grados
    Retorna: diccionario con vf, altura_max, tiempo_caida, alcance_max
    """
    g = 9.81  
    theta = math.radians(angulo_grados)

    v0x = v0 * math.cos(theta)  
    v0y = v0 * math.sin(theta)   

 
    t_subida = v0y / g

   
    altura_max = altura0 + v0y * t_subida - 0.5 * g * t_subida**2

   
    a_coef = 0.5 * g
    b_coef = -v0y
    c_coef = -altura0

    discriminante = b_coef**2 - 4 * a_coef * c_coef
    if discriminante < 0:
        raise ValueError("No hay solución real para el tiempo de caída.")

    t1 = (-b_coef + math.sqrt(discriminante)) / (2 * a_coef)
    t2 = (-b_coef - math.sqrt(discriminante)) / (2 * a_coef)
    tiempo_caida = max(t1, t2)  

    
    vfy = v0y - g * tiempo_caida
    vf = math.sqrt(v0x**2 + vfy**2)

    
    alcance_max = v0x * tiempo_caida

    return {
        "vf": vf,
        "altura_max": altura_max,
        "tiempo_caida": tiempo_caida,
        "alcance_max": alcance_max,
        "v0x": v0x,
        "v0y": v0y,
        "t_subida": t_subida,
    }
