# SISTEMA DE INVENTARIO MEJORADO

class Producto:
    def __init__(self, codigo, nombre, cantidad, precio):
        self.codigo = codigo
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | Stock:{self.cantidad} | ${self.precio}"

    def to_line(self):
        return f"{self.codigo},{self.nombre},{self.cantidad},{self.precio}\n"


class Inventario:

    def __init__(self):
        self.archivo = "inventario.txt"
        self.productos = []
        self.cargar()

    def cargar(self):
        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    c,n,ca,p = linea.strip().split(",")
                    self.productos.append(Producto(c,n,int(ca),float(p)))
        except FileNotFoundError:
            open(self.archivo,"w").close()

    def guardar(self):
        try:
            with open(self.archivo,"w") as f:
                for p in self.productos:
                    f.write(p.to_line())
        except:
            print("Error al guardar")

    def agregar(self, producto):
        if any(p.codigo==producto.codigo for p in self.productos):
            print("Ya existe")
        else:
            self.productos.append(producto)
            self.guardar()
            print("Agregado")

    def eliminar(self, codigo):
        self.productos=[p for p in self.productos if p.codigo!=codigo]
        self.guardar()

    def actualizar(self, codigo, cantidad=None, precio=None):
        for p in self.productos:
            if p.codigo==codigo:
                if cantidad: p.cantidad=cantidad
                if precio: p.precio=precio
                self.guardar()

    def buscar(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def mostrar(self):
        for p in self.productos:
            print(p)


# MENU

inv = Inventario()

while True:

    print("\n1 Agregar 2 Eliminar 3 Actualizar 4 Buscar 5 Mostrar 6 Salir")

    op = input("Opcion: ")

    if op=="1":
        inv.agregar(Producto(
            input("Codigo: "),
            input("Nombre: "),
            int(input("Cantidad: ")),
            float(input("Precio: "))
        ))

    elif op=="2":
        inv.eliminar(input("Codigo: "))

    elif op=="3":
        inv.actualizar(
            input("Codigo: "),
            input("Cantidad: "),
            input("Precio: ")
        )

    elif op=="4":
        for p in inv.buscar(input("Nombre: ")):
            print(p)

    elif op=="5":
        inv.mostrar()

    elif op=="6":
        break