menu = {
    "pepperoni": 17000,
    "mozzarella": 15000,
    "rúcula": 14500,
    "provolone": 16000,
    "cantimpalo": 17000
}

carrito = []  # Lista vacía para el carrito

print(" ¡Bienvenido a la Pizzería!")
print("Estas son las pizzas disponibles:")
for pizza, precio in menu.items():
    print(f" - {pizza.capitalize()}: ${precio}")

while True:
    seleccion = input("\nIngrese qué pizza quiere (o escriba SALIR para pagar): ").lower()
    if seleccion == "salir":
        break
    elif seleccion in menu:
        carrito.append(seleccion)
        print(f"{seleccion.capitalize()} añadida. Tu carrito ahora tiene: {carrito}")
    else:
        print(" No tenemos esa pizza, intente de nuevo.")

# Calcular total
if carrito:
    total = sum(menu[pizza] for pizza in carrito)
    print("\n Tu compra:")
    for pizza in carrito:
        print(f" - {pizza.capitalize()}: ${menu[pizza]}")
    print(f" Total a pagar: ${total}")
else:
    print("\nNo compraste nada. ¡Vuelve pronto!")
