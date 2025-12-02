numero1 = 15      # int: número entero
numero2 = 4.5     # float: número decimal
numero3 = 10      # int: otro entero
suma = numero1 + numero2            # 15 + 4.5 = 19.5
resta = numero1 - numero3           # 15 - 10 = 5
multiplicacion = numero2 * numero3  # 4.5 * 10 = 45.0
division = numero1 / numero3        # 15 / 10 = 1.5
division_entera = numero1 // numero3  # 15 // 10 = 1
modulo = numero1 % numero3             # 15 % 10 = 5
potencia = numero3 ** 2                # 10 ** 2 = 100
print("=== CALCULADORA BÁSICA ===")
print(f"Números: {numero1}, {numero2}, {numero3}")
print(f"Suma: {numero1} + {numero2} = {suma}")
print(f"Resta: {numero1} - {numero3} = {resta}")
print(f"Multiplicación: {numero2} * {numero3} = {multiplicacion}")
print(f"División: {numero1} / {numero3} = {division}")
print(f"División entera: {numero1} // {numero3} = {division_entera}")
print(f"Módulo: {numero1} % {numero3} = {modulo}")
print(f"Potencia: {numero3} ** 2 = {potencia}")
resultado_redondeado = round(division, 2)
print(f"División redondeada: {resultado_redondeado}")
