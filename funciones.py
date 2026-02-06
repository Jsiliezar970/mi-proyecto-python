#funciones de sistema de inventario 

def registrar(dic):
    codigo = input("Codigo del item: ")

    if codigo in dic:
        print("Este item ya ha sido registrado.")
        return
    
    nombre = input("Nombre del item: ").strip().upper()
    precio = float(input("Precio del item: "))
    stock = int(input("Cantidad de stock: "))

    dic[codigo]= {  
        "nombre":nombre,
        "precio":precio,
        "stock":stock
        }
    
    print("Item Registrado Exitosamente")



def agregar_stock(dic):

    codigo = input("Ingresa el codigo del item: ").strip().lower()

    if codigo not in dic:
        print("Este codigo de item no exite")
        return
    
    new_stock = input(f"Cuantos {codigo} vas agregar a stock: ")
    
    if not new_stock.isdigit():
        print("Tienes que ingresar un numero.")
        return
    
    new_stock = int(new_stock)

    if new_stock <= 0:
        print("La cantidad debe ser mayor que 0.")
        return

    dic[codigo]["stock"] += new_stock

    print(f"fueron agregados la cantidad de {new_stock} en el inventario ")
    print(f'Stock actualizado. ahora hay {dic[codigo]['stock']} unidades.')


def sale_item(dic):
     
    codigo = input("ingresa el codigo del item a vender: ")

    if codigo not in dic:
        print("Este numero de item es invalido intenta otro.")
        return
    
    cantidad_vender = int(input(f"cuantos articulos con codigo {codigo} vas a vender:  "))

    dic[codigo] ['stock'] -= cantidad_vender

    print('Gracias por tu compra')
    print(f'Stock actualizado. ahora hay {dic[codigo]['stock']} unidades.')


def mostrar_inventario(dic):
    if not dic:
        print("No hay articulos registrados")
        return
    
    valor_total_stock = 0
    for codigo, datos in dic.items():
        
        print(f'\ncodigo {codigo}') 
        print(f'nombre: {datos["nombre"]}')
        print(f'precio: {datos["precio"]}')
        print(f'cantidad: {datos["stock"]}')
        total_item = datos['stock']*datos['precio']
        print(f'Valor total de este item: ${total_item:.2f}')

        valor_total_stock += total_item

    print('\n ****************************')
    print(f'valor total de inventario: ${valor_total_stock:.2f}')
