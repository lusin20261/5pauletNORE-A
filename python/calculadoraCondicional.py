print("======================================")
print("         CALCULADORA GAELICA")
print("======================================")

while True:
    print("")
    print("¿Que operacion deceas hacer mi querido causa?GAAAA")
    print("1.sumar")
    print("2.restar")
    print("3.multiplicacio")
    print("4.divicion")
    print("5.potencia")
    print("6.radicacion")
    print("7. ): no preciones esto pe mi causa: salir")
    print("---------------------------------------------------")

    opcion = input("Elige una opción causa:  ")

    if opcion == "1":
        num1 = input("escribe el primer digito causa:  ")
        num1 = int(num1)
        num2 = input("escribe el segundo digito causa:  ")
        num2 = int(num2)
        print("El resultado mi causa es:",num1+num2)

    elif opcion == "2":
        num1 = input("escribe el primer digito causa:  ")
        num1 = int(num1)
        num2 = input("escribe el segundo digito causa:  ")
        num2 = int(num2)
        print("El resultado mi causa es:",num1-num2)

    elif opcion == "3":
        num1 = input("escribe el primer digito causa:  ")
        num1 = int(num1)
        num2 = input("escribe el segundo digito causa:  ")
        num2 = int(num2)
        print("El resultado mi causa es:",num1*num2)

    elif opcion == "4":
        num1 = input("escribe el primer digito causa:  ")
        num1 = int(num1)
        num2 = input("escribe el segundo digito causa:  ")
        num2 = int(num2)
        print("El resultado mi causa es:",num1/num2)

    elif opcion == "5":
        num1 = input("escribe el primer digito causa:  ")
        num1 = int(num1)
        num2 = input("escribe el segundo digito causa:  ")
        num2 = int(num2)
        print("El resultado mi causa es:",num1**num2)

    elif opcion == "6":
        num1 = input("escribe el primer digito causa:  ")
        num1 = int(num1)
        num2 = input("escribe el segundo digito causa:  ")
        num2 = int(num2)
        print("El resultado mi causa es:",num1**(1/num2))

    elif opcion == "7":
        print("Gracias por usar mi calculadora causa gaa ):")
        break                    
    
    else:
        print("Opcion incorecta causa ):<")