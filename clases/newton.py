def diferencias_divididas(x_datos, y_datos):
    """
    Calcula la tabla de diferencias divididas de Newton.
    Retorna la tabla completa y los coeficientes (primera fila diagonal).
    """
    n = len(x_datos)
    
    tabla = [[0.0] * n for _ in range(n)]
    for i in range(n):
        tabla[i][0] = y_datos[i]

    for j in range(1, n):
        for i in range(n - j):
            tabla[i][j] = (tabla[i + 1][j - 1] - tabla[i][j - 1]) / (x_datos[i + j] - x_datos[i])

    coeficientes = [tabla[0][j] for j in range(n)]
    return tabla, coeficientes


def interpolacion_newton(x_datos, y_datos, x_interp):
    """
    Interpolación de Newton con diferencias divididas.
    Retorna: (resultado, pasos_texto)
    """
    n = len(x_datos)
    tabla, coefs = diferencias_divididas(x_datos, y_datos)

    pasos = []
    pasos.append("=== INTERPOLACIÓN DE NEWTON (DIFERENCIAS DIVIDIDAS) ===\n")
    pasos.append(f"Datos: X={x_datos}, Y={y_datos}")
    pasos.append(f"Valor a interpolar: x = {x_interp}\n")

   
    pasos.append("--- Tabla de Diferencias Divididas ---")
    encabezado = f"{'i':>3}  {'Xi':>6}  {'f[xi]':>10}"
    for j in range(1, n):
        encabezado += f"  {'f[' + ','.join([str(k) for k in range(j+1)]) + ']':>14}"
    pasos.append(encabezado)

    for i in range(n):
        fila = f"{i:>3}  {x_datos[i]:>6}  {tabla[i][0]:>10.4f}"
        for j in range(1, n - i):
            fila += f"  {tabla[i][j]:>14.6f}"
        pasos.append(fila)

    pasos.append("")
    pasos.append("--- Coeficientes del polinomio ---")
    for j in range(n):
        pasos.append(f"  b{j} = {coefs[j]:.6f}")

    
    pasos.append("\n--- Evaluación del polinomio ---")
    resultado = coefs[n - 1]
    for k in range(n - 2, -1, -1):
        resultado = coefs[k] + resultado * (x_interp - x_datos[k])

    
    terminos = [f"{coefs[0]:.4f}"]
    producto_acum = ""
    for j in range(1, n):
        producto_acum += f"(x - {x_datos[j-1]})"
        terminos.append(f"{coefs[j]:.6f} * {producto_acum}")
    pasos.append("P(x) = " + "\n      + ".join(terminos))

    pasos.append(f"\nP({x_interp}) = {resultado:.4f}")
    return resultado, "\n".join(pasos)
