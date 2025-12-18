class OperadorError(Exception):
    pass

print("Operadores disponibles: + - * /")
print("Ingrese la operacion que desee realizar (Ejem: 4 * 9) : ")
operacion = input().strip()

arrayOperacion = operacion.split(" ")
try:
    num1 = float(arrayOperacion[0])
    operador = arrayOperacion[1]
    if (operador not in ["+", "-", "*", "/"]):
        raise OperadorError
    num2 = float(arrayOperacion[2])
    match operador:
        case "+": print(f"Resultado: {num1+num2}")
        case "-": print(f"Resultado: {num1-num2}")
        case "*": print(f"Resultado: {num1*num2}")
        case "/" if num2 == 0: print("No se puede dividir entre 0.")
        case "/": print(f"Resultado: {num1/num2}")

except IndexError:
    print("Por favor ingresar la operacion en el formato requerido.")
except ValueError:
    print("Por favor ingresar numeros validos.")
except OperadorError:
    print("Por favor ingresar un operador valido.")
