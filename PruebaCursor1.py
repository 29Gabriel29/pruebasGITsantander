# Crear una calculadora que mediante menu interactivo permita al usuario ingresar 2 numeros y elegir la operacion deseada (suma, resta, multiplicacion, division). Debe tener en cuenta numeros reales y salir recien cuanto el usuario opte por esa opcion
import os
def limpiar_pantalla():

        os.system("cls" if os.name == "nt" else "clear")    
def mostrar_menu():

    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    
def obtener_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion: "))
            if 1 <= opcion <= 5:
                return opcion
            else:
                print("Opcion no valida. Intente nuevamente.")
        except ValueError:
            print("Ingrese un numero valido. Intente nuevamente.")

def obtener_numeros():
    while True:
        try:
            num1 = float(input("Ingrese el primer numero: "))
            num2 = float(input("Ingrese el segundo numero: "))
            return num1, num2
        except ValueError:
            print("Ingrese numeros validos. Intente nuevamente.")

def calcular(operacion, num1, num2):        
    if operacion == 1:
        return num1 + num2
    elif operacion == 2:
        return num1 - num2
    elif operacion == 3:
        return num1 * num2
    elif operacion == 4:
        if num2 == 0:
            return "Error: No se puede dividir por cero"
        return num1 / num2
    else:
        return "Opcion no valida"

def main():
    while True:
        limpiar_pantalla()
        mostrar_menu()
        opcion = obtener_opcion()
        if opcion == 5:
            print("Gracias por usar la calculadora. ¡Hasta luego!")
            break
        num1, num2 = obtener_numeros()
        resultado = calcular(opcion, num1, num2)
        print(f"El resultado de la operacion es: {resultado}")
        input("Presione Enter para continuar...")

if __name__ == "__main__":
    main()  
