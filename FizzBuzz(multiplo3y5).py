#trabajar una funcion FizzBuzz con numeros del 1 al 50, si el numero es multiplo de 3, imprimir Fizz, si el numero es multiplo de 5, imprimir Buzz, si el numero es multiplo de 3 y 5, imprimir FizzBuzz    
def fizzbuzz(numero):
    if numero % 3 == 0 and numero % 5 == 0:
        return "FizzBuzz"
    elif numero % 3 == 0:
        return "Fizz"
    elif numero % 5 == 0:
        return "Buzz"
    else:
        return numero

for i in range(1, 51):
    print(fizzbuzz(i))