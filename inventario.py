class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def vender(self, cantidad):
        print(f"--- PROCESANDO VENTA: {self.nombre} (Cantidad: {cantidad}) ---")
        if self.stock >= cantidad:
            self.stock -= cantidad
            print(f"Venta exitosa. Stock restante de {self.nombre}: {self.stock}")
        else:
            print(f"ERROR: Stock insuficiente para {self.nombre}. Solo quedan {self.stock} unidades.")

# 1. Crear lista de productos
bodega = [
    Producto("Laptop Odoo", 1200, 5),
    Producto("Mouse Gamer", 25, 10),
    Producto("Monitor 4K", 400, 2)
]

# 2. Mostrar inventario inicial
print("===== ESTADO INICIAL DE BODEGA =====")
for p in bodega:
    print(f"Producto: {p.nombre} | Precio: €{p.precio} | Stock: {p.stock}")

print("\n")

# 3. Ejecutar ventas de prueba
bodega[0].vender(3)  # Venta exitosa
bodega[2].vender(5)  # Error (No hay suficiente)

# 4. Mostrar inventario final
print("\n===== ESTADO FINAL DE BODEGA =====")
for p in bodega:
    print(f"Producto: {p.nombre} | Stock actualizado: {p.stock}")
        