def valNombre(varNombre):
    if varNombre.strip() == "":
        return False
    else:
        return True

def valStock(varStock):
    if varStock >=0 and varStock <=100:
        return True
    else:
        return False

def valPrecio(varPrecio):
    if varPrecio > 0:
        return True
    else:
        return False

def buscarPosicion(lista, nombre):
    pos=-1
    for i in range (len(lista)):
        if lista[i]['nombre'] == nombre:
            pos=i
            break
    return pos

def buscar(lista):
    nombre=input("ingrese el nombre a buscar: ")
    ubicacion = buscarPosicion(lista, nombre)
    if ubicacion>=0:
        print("elemento existe. ")
    else:
        print("elemento no existe. ")
            

def eliminar(lista):
    nombre=input("ingrese el nombre a eliminar: ")
    ubicacion = buscarPosicion(lista, nombre)
    if ubicacion >=0 :
        lista.pop(ubicacion)
        print("elemento eliminado. ")
    else:
        print("elemento no existe. ")

def varEstado(lista):
    for producto in (lista):
        if producto['stock']>=50:
            producto['estado']= "EN OFERTA"
        elif producto['stock'] == 0:
            producto['estado']= "AGOTADO"
        else:
            producto['estado']= "PRECIO NORMAL"
                    
def mostrar(lista):
    print("="*60)
    print("===INVENTARIO DE PRODUCTOS===")
    for i in range(len(lista)):
        print(f"Producto:{lista[i]['nombre']} ")
        print(f"Stock:{lista[i]['stock']} ")
        print(f"Precio:{lista[i]['precio']} ")
        print(f"Estado:{lista[i]['estado']} ")
        print("*"*60)

def agregar(listaProductos):
    while True:
        varNombre=input("ingrese el nombre del producto: ")
        if valNombre(varNombre) == False:
            print("no puede estar vacio.")
        else:
            break
    while True:
        try:
            varStock=int(input("ingrese stock del producto 1-100: "))
            if valStock(varStock):
                break
            else:
                print("ingrese numero dentro del rango")
        except ValueError:
            print("error, ingrese caracter numerico entero positivo")
            
    while True:
        try:
            varPrecio=float(input("ingrese precio del producto: "))
            if valPrecio(varPrecio):
                break
            else:
                print("ingrese precio con decimales. ")
        except ValueError:
            print("error, ingrese caracter numerico positivo")

            
    varEstado=False
    dicDatos={'nombre': varNombre,
              'stock': varStock,
              'precio': varPrecio,
              'estado': varEstado}
    listaProductos.append(dicDatos)


def menu():
    print("Sistema de Control de Inventario")
    print("1-. Agregar producto.")
    print("2-. Buscar producto.")
    print("3-. Eliminar Producto.")
    print("4-. Actualizar estado.")
    print("5-. Mostrar productos.")
    print("6-. Salir.")

def opciones():
    while True:
        try:
            opc= int(input("ingrese su opcion del 1 al 6: "))
            if opc >= 1 and opc <= 6:
                op=opc
                return op
            else:
                print("ingrese opcion valida del 1 - 6. ")
        except ValueError:
            print("error, ingrese caracter numerico positivo. ")
listaProductos=[]
while True:
    menu()
    opc =opciones()
    
    if opc==1:
        print("Agregar. ")
        agregar(listaProductos)
    elif opc==2:
        print("Buscar. ")
        buscar(listaProductos)
    elif opc==3:
        print("Eliminar. ")
        eliminar(listaProductos)
    elif opc==4:
        print("Actualizar. ")
        varEstado(listaProductos)
    elif opc==5:
        print("Mostrar. ")
        mostrar(listaProductos)
    elif opc==6:
        print("Salir. ")
        break


        
