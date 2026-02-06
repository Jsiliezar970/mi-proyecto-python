#sistema de inventario de productos electronicos

from funciones import mostrar_inventario, registrar,agregar_stock,sale_item

inventario = {}

while True:
    print('\nSistema de inventario')
    print('\n1.Registrar producto')
    print('2.Agregar stock')
    print('3.Vender producto')
    print('4.Mostrar inventario')
    print('5.Valor total del inventario')
    print('6.salir')
    print("------------------------------")

    entrada = input("\nDigita un numero o 'salir': ").strip().lower()

    if entrada == "salir":
        break

    if not entrada.isdigit():
        print("\nDebes Ingresar un numero valido")
        continue

    seleccion = int(entrada)

    if seleccion == 1: 
        #Registrar producto1
        registrar(inventario)
    elif seleccion == 2:
        #Agregar Stock
        agregar_stock(inventario)
    elif seleccion == 3:
        #vender producto
        sale_item(inventario)
    elif seleccion == 4:
        #mostrar inventario  
        mostrar_inventario(inventario)
    elif seleccion == 6:
        break
    else:
        print("seleccion incorrecta intenta un numero valido")

print("Hemos salido del sistema")

