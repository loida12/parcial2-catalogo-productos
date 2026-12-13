import random
import time


class Producto:
    def __init__(self, id_prod, nombre, precio, categoria, stock, calificacion):
        self.id = id_prod
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.stock = stock
        self.calificacionPromedio = calificacion

    def __repr__(self):
        return (
            f"[{self.id}] {self.nombre} ({self.categoria}) - "
            f"${self.precio:.2f} | Stock: {self.stock} | Calificacion: {self.calificacionPromedio}"
        )


def crear_catalogo(total=50):
    categorias = ["Electrónica", "Ropa", "Libros", "Hogar"]
    nombres = {
        "Electrónica": [
            "Audífonos Bluetooth",
            "Teclado Mecánico",
            "Mouse Inalámbrico",
            "Monitor LED",
            "Cargador Rápido",
            "Smartwatch",
            "Altavoz Portátil",
        ],
        "Ropa": [
            "Camisa de Algodón",
            "Pantalón Jean",
            "Chaqueta Impermeable",
            "Zapatillas Deportivas",
            "Sudadera con Capucha",
            "Gorra Clásica",
        ],
        "Libros": [
            "Introducción a los Algoritmos",
            "Cien Años de Soledad",
            "Clean Code",
            "El Principito",
            "Historia Universal",
            "Arquitectura Limpia",
        ],
        "Hogar": [
            "Cafetera Eléctrica",
            "Lámpara de Escritorio",
            "Juego de Sábanas",
            "Sartén Antiadherente",
            "Organizador de Madera",
            "Licuadora",
        ],
    }
    variantes = [
        "Pro",
        "Plus",
        "Básico",
        "Edición Especial",
        "Compacto",
        "Clásico",
        "Moderno",
        "Ultra",
    ]
    productos = []

    for num in range(1, total + 1):
        cat = random.choice(categorias)
        nom = f"{random.choice(nombres[cat])} {random.choice(variantes)}"

        if cat == "Electrónica":
            precio = round(random.uniform(25.0, 450.0), 2)
        elif cat == "Hogar":
            precio = round(random.uniform(15.0, 180.0), 2)
        elif cat == "Ropa":
            precio = round(random.uniform(12.0, 95.0), 2)
        else:
            precio = round(random.uniform(10.0, 60.0), 2)

        stock = random.randint(0, 150)
        calif = round(random.uniform(1.0, 5.0), 1)
        productos.append(Producto(num, nom, precio, cat, stock, calif))

    return productos


# Ordenamiento por insercion
def orden_insercion(datos, criterio):
    lista = datos.copy()
    for i in range(1, len(lista)):
        actual = lista[i]
        pos = i - 1
        while pos >= 0 and criterio(actual, lista[pos]):
            lista[pos + 1] = lista[pos]
            pos -= 1
        lista[pos + 1] = actual
    return lista


# Ordenamiento por mezcla (merge sort)
def orden_mezcla(datos, criterio):
    if len(datos) <= 1:
        return datos
    mitad = len(datos) // 2
    izq = orden_mezcla(datos[:mitad], criterio)
    der = orden_mezcla(datos[mitad:], criterio)
    return mezclar_listas(izq, der, criterio)


def mezclar_listas(izq, der, criterio):
    salida = []
    i = 0
    j = 0
    while i < len(izq) and j < len(der):
        if criterio(izq[i], der[j]):
            salida.append(izq[i])
            i += 1
        else:
            salida.append(der[j])
            j += 1
    salida.extend(izq[i:])
    salida.extend(der[j:])
    return salida


# Ordenamiento rapido (quick sort)
def orden_rapido(datos, criterio):
    if len(datos) <= 1:
        return datos
    pivote = datos[len(datos) // 2]
    menores = [x for x in datos if criterio(x, pivote)]
    iguales = [
        x for x in datos if not criterio(x, pivote) and not criterio(pivote, x)
    ]
    mayores = [x for x in datos if criterio(pivote, x)]
    return (
        orden_rapido(menores, criterio)
        + iguales
        + orden_rapido(mayores, criterio)
    )


# Busqueda binaria por ID (requiere lista ordenada por ID)
def buscar_por_id(lista_ordenada, id_buscado):
    izq = 0
    der = len(lista_ordenada) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista_ordenada[medio].id == id_buscado:
            return lista_ordenada[medio]
        elif lista_ordenada[medio].id < id_buscado:
            izq = medio + 1
        else:
            der = medio - 1
    return None


# Busqueda lineal por parte del nombre
def buscar_por_nombre(datos, texto):
    texto = texto.lower()
    encontrados = []
    for prod in datos:
        if texto in prod.nombre.lower():
            encontrados.append(prod)
    return encontrados


if __name__ == "__main__":
    random.seed(42)
    catalogo = crear_catalogo(50)

    criterio_precio = lambda a, b: a.precio < b.precio
    criterio_calif = lambda a, b: a.calificacionPromedio > b.calificacionPromedio
    criterio_id = lambda a, b: a.id < b.id

    algoritmos = [
        ("Insertion Sort", orden_insercion),
        ("Merge Sort", orden_mezcla),
        ("Quick Sort", orden_rapido),
    ]

    for nombre_alg, fn in algoritmos:
        inicio = time.perf_counter()
        fn(catalogo, criterio_precio)
        fin = time.perf_counter()
        print(f"Precio - {nombre_alg}: {(fin - inicio) * 1000:.6f} ms")

    for nombre_alg, fn in algoritmos:
        inicio = time.perf_counter()
        fn(catalogo, criterio_calif)
        fin = time.perf_counter()
        print(f"Calificacion - {nombre_alg}: {(fin - inicio) * 1000:.6f} ms")

    catalogo_id = orden_mezcla(catalogo, criterio_id)
    ids_si = random.sample(range(1, 51), 10)
    ids_no = [101, 105, 120, 150, 200, 250, 300, 310, 400, 500]

    inicio = time.perf_counter()
    for prod_id in ids_si + ids_no:
        buscar_por_id(catalogo_id, prod_id)
    fin = time.perf_counter()
    print(f"Busqueda Binaria ID (20 consultas): {(fin - inicio) * 1000:.6f} ms")

    consultas_nombre = [
        "Camisa",
        "Pro",
        "Plus",
        "Monitor",
        "Libro",
        "Café",
        "Algodón",
        "Clásico",
        "Code",
        "Mouse",
        "Lavadora",
        "Bicicleta",
        "Perfume",
        "Guitarra",
        "Televisor",
        "Zapatos",
        "Reloj",
        "Mesa",
        "Silla",
        "Cuaderno",
    ]

    inicio = time.perf_counter()
    for palabra in consultas_nombre:
        buscar_por_nombre(catalogo, palabra)
    fin = time.perf_counter()
    print(f"Busqueda Lineal Nombre (20 consultas): {(fin - inicio) * 1000:.6f} ms")
