#Actividad 1 y 2
import csv

with open("productos.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Lapicera,120.5,30\n")
    archivo.write("Cuaderno,450.0,15\n")
    archivo.write("Goma,80.0,50\n")

with open("productos.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        linea = linea.strip()  
        nombre, precio, cantidad = linea.split(",")  

        print(f"Producto: {nombre} | Precio: ${precio} | Cantidad: {cantidad}")

#Actividad 3

    nuevo_prod = input("Ingrese el nombre de un nuevo producto: ")
    while True:#utilizo un while para que vuelva a preguntar en caso de ingresar mal el dato
        try:
            nuevo_precio = int(input("Precio: "))
            break
        except ValueError:
            print("Error, debe ingresar valores numericos") #utilizamos ValueError para robustez

    while True:
        try:
            nueva_cant = int(input("Cantidad: "))
            break
        except ValueError:
            print("Error, debe ingresar valores numericos")


with open("productos.txt", "a", encoding="utf-8") as archivo: #utilizo "a" (append) para escribir al final sin borrar
        archivo.write(f"{nuevo_prod}, {nuevo_precio}, {nueva_cant}")
    
        print("Producto agregado correctamente.")

#Actividad 4
productos = []

with open("productos.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        linea = linea.strip()
        if linea:  # evitar líneas vacías
            nombre, precio, cantidad = linea.split(",")
            producto = {
                "nombre": nombre,
                "precio": float(precio),
                "cantidad": int(cantidad)
            }
            productos.append(producto)

print("Lista de productos cargados:")
for p in productos:
    print(p)


#Actividad 5
nombre_buscar = input("Ingrese el nombre del producto a buscar: ").strip().lower()

encontrado = False #uso un booleano para determinar el encontrado

for producto in productos:
    if producto["nombre"].lower() == nombre_buscar:
        print(f"Producto encontrado:")
        print(f"Nombre: {producto['nombre']}")
        print(f"Precio: ${producto['precio']}")
        print(f"Cantidad: {producto['cantidad']}")
        encontrado = True
        break

if not encontrado:
    print("Error: el producto no existe en la lista.")

#Actividad 6
#Utilizo "w" para sobreescribir, recorro con un for para usar "write"
#Convierto en una cadena, usando un f string
with open("productos.txt", "w", encoding="utf-8") as archivo:
    for p in productos:
        archivo.write(f"{p['nombre']},{p['precio']},{p['cantidad']}\n")

