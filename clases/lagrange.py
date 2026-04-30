def interpolacion_lagrange(x_datos, y_datos, x_interp):
    """
    Interpolación de Lagrange.
    x_datos: lista de valores X conocidos
    y_datos: lista de valores Y conocidos
    x_interp: valor X a interpolar
    Retorna: (resultado, pasos_texto)
    """
    n = len(x_datos)
    resultado = 0.0
    pasos = []
    pasos.append("=== INTERPOLACIÓN DE LAGRANGE ===\n")
    pasos.append(f"Datos: X={x_datos}, Y={y_datos}")
    pasos.append(f"Valor a interpolar: x = {x_interp}\n")

    for i in range(n):
        numerador = 1.0
        denominador = 1.0
        terminos_num = []
        terminos_den = []

        for j in range(n):
            if j != i:
                numerador *= (x_interp - x_datos[j])
                denominador *= (x_datos[i] - x_datos[j])
                terminos_num.append(f"({x_interp} - {x_datos[j]})")
                terminos_den.append(f"({x_datos[i]} - {x_datos[j]})")

        Li = numerador / denominador
        contribucion = Li * y_datos[i]
        resultado += contribucion

        num_str = " * ".join(terminos_num)
        den_str = " * ".join(terminos_den)
        pasos.append(f"L{i}(x) = [{num_str}] / [{den_str}]")
        pasos.append(f"L{i}({x_interp}) = {numerador:.4f} / {denominador:.4f} = {Li:.6f}")
        pasos.append(f"Contribución: L{i} * Y{i} = {Li:.6f} * {y_datos[i]} = {contribucion:.6f}\n")

    pasos.append(f"P({x_interp}) = {resultado:.4f}")
    return resultado, "\n".join(pasos)
