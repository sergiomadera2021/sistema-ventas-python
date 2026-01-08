precio_a = 1200
precio_b = 2000
precio_c = 5000
#  3
stock_a = 20
stock_b = 15
stock_c = 10
total_mes = 0

# VARIBLES PARA CONTAR VENTAS TOTALES 
ventas_a = 0
ventas_b = 0
ventas_c = 0


#DEF DE EJEMPLO
def calcular_subtotal(promo_a, promo_b, promo_c):
    subtotal = (promo_a * precio_a) + (promo_b * precio_b) + (promo_c * precio_c)
    if promo_a > 0 and promo_b > 0:
        descuento = (promo_a * precio_a + promo_b * precio_b) * 0.40
        subtotal = subtotal - descuento
        print("Descuento aplicado: -$", descuento)
    return subtotal
#DEF DE EJEMPLO

#  1 
def mostrar_menu():
    print("-----------------------------------")
    print("        MENÚ PRINCIPAL")
    print("-----------------------------------")
    print("1. Registrar ventas de un día")
    print("2. Consultar total recaudado en el mes")
    print("3. Consultar stock disponible")
    print("4. Salir")
    print("----------------------------------")

#  5
def mostrar_stock(stock_a, stock_b, stock_c):
    print("-----------------------------------")
    print("        STOCK DISPONIBLE           ")
    print("-----------------------------------")
    print("Promo A:", stock_a, "unidades")
    print("Promo B:", stock_b, "unidades")
    print("Promo C:", stock_c, "unidades")
    print("-----------------------------------")

#  2
def calcular_subtotal(promo_a, promo_b, promo_c):
    subtotal = (promo_a * precio_a) + (promo_b * precio_b) + (promo_c * precio_c)
    if promo_a > 0 and promo_b > 0:
        descuento = (promo_a * precio_a + promo_b * precio_b) * 0.40
        subtotal = subtotal - descuento
        print("Descuento aplicado: -$", descuento)
    return subtotal

# 2 Y 3 
def registrar_ventas_dia(stock_a, stock_b, stock_c, total_mes, ventas_a, ventas_b, ventas_c):# RECIBO VALOR DE LAS VARIBLES "TOTAL_MES", "STOCK" Y HAORA CONTADOR DE "VENTAS".
    total_dia = 0
    clientes = 0
    continuar = "si"

    print("-----------------------------------")
    print("       NUEVO DÍA DE VENTAS         ")
    print("-----------------------------------")

    while continuar.lower() == "si":
        print("--------- Nuevo Cliente ----------")
        print(" Stock disponible: A =", stock_a, ", B =", stock_b, ", C =", stock_c)
        promo_a = int(input("¿Cuántas promo A ($1200) quiere?: "))
        promo_b = int(input("¿Cuántas promo B ($2000) quiere?: "))
        promo_c = int(input("¿Cuántas promo C ($5000) quiere?: "))
       
       #  3
        if promo_a > stock_a:
            print(" Solo hay", stock_a, "unidades de la promo A. Se ajustará la venta.")
            promo_a = stock_a
        if promo_b > stock_b:
            print(" Solo hay", stock_b, "unidades de la promo B. Se ajustará la venta.")
            promo_b = stock_b
        if promo_c > stock_c:
            print(" Solo hay", stock_c, "unidades de la promo C. Se ajustará la venta.")
            promo_c = stock_c
        if promo_a == 0 and promo_b == 0 and promo_c == 0:
            print("No hay stock disponible para este cliente.")
            continuar = input("¿Atender otro cliente? (si/no): ")
            continue
        subtotal = calcular_subtotal(promo_a, promo_b, promo_c)
        print("Total a pagar por este cliente:", subtotal)

       # ACA ACTUALIZO EL "STOCK"
        stock_a = stock_a - promo_a
        stock_b = stock_b - promo_b
        stock_c = stock_c - promo_c
       # ACUMULA LAS VENTAS DE PROMOS PARA DESPUES MOSTRAR CUAL PROMO FUE LA MAS VENDIDA (CALCULA)
        ventas_a = ventas_a + promo_a
        ventas_b = ventas_b + promo_b
        ventas_c = ventas_c + promo_c

        total_dia = total_dia + subtotal
        clientes = clientes + 1 
        print("-----------------------------------")
        continuar = input("¿Atender otro cliente en este día? (si/no): ")
    print("-----------------------------------")
    print("         CIERRE DEL DÍA")
    print("-----------------------------------")
    print("Clientes atendidos:", clientes)
    print("Total recaudado en el día: $", total_dia)
    print("-----------------------------------")
    total_mes = total_mes + total_dia
    return stock_a, stock_b, stock_c, total_mes, ventas_a, ventas_b, ventas_c  # DEVUELVE TODOS LOS RESULTADOS A "REGISTRAR VENTA DIA" 

#  4
def mostrar_total_mes(total_mes):
    print("-----------------------------------")
    print(" Total recaudado en el mes hasta ahora: $", total_mes)
    print("-----------------------------------")

#  6
def cerrar_sistema(total_mes, stock_a, stock_b, stock_c, ventas_a, ventas_b, ventas_c): # CIERRO EL SISTEMA Y MUESTRO LAS PROMOS MAS VENDIDAS ETC. 
    print("-----------------------------------")
    print("       CIERRE FINAL DEL MES        ")
    print("-----------------------------------")
    print("Total recaudado en el mes: $", total_mes)
    print("Stock final:")
    print("Promo A:", stock_a)
    print("Promo B:", stock_b)
    print("Promo C:", stock_c)
    print("-----------------------------------")

    # IF DE LA PROMO MAS VENDIDA Y LO MUESTRO
    print("Promociones vendidas en total:")
    print("A:", ventas_a, "unidades")
    print("B:", ventas_b, "unidades")
    print("C:", ventas_c, "unidades")

    # ACA SI LA CANTIDAD DE PROMO ES MAYOR A LA QUE SIGUE PASA Y MUESTRA LA MAS VENDIDAS DE LAS TRES, SI TENEMOS LAS MISMA CANTIDAD DE PROMOS MUESTRA TENEMOS UN EMPATE EN LAS PROMOS
    if ventas_a > ventas_b and ventas_a > ventas_c:
        print(" La promo más vendida fue la **PROMO A**.")
    elif ventas_b > ventas_a and ventas_b > ventas_c:
        print(" La promo más vendida fue la **PROMO B**.")
    elif ventas_c > ventas_a and ventas_c > ventas_b:
        print(" La promo más vendida fue la **PROMO C**.")
    else:
         print(" Hubo empate entre promociones.")
    print("-----------------------------------")

#  1
opcion = 0
while opcion != 4:
    # LLAMO EL MENU PRINCIPAL CON EL "DEF"
    mostrar_menu()
    opcion = int(input("Elige una opción: "))
    if opcion == 1:
        stock_a, stock_b, stock_c, total_mes, ventas_a, ventas_b, ventas_c = registrar_ventas_dia(  
            stock_a, stock_b, stock_c, total_mes, ventas_a, ventas_b, ventas_c ) #LLAMO A "REGISTRAS VENTAS DIA" ACTUALIZADO 
    elif opcion == 2:
        mostrar_total_mes(total_mes)
    elif opcion == 3:
        mostrar_stock(stock_a, stock_b, stock_c)
    elif opcion == 4:
        cerrar_sistema(total_mes, stock_a, stock_b, stock_c, ventas_a, ventas_b, ventas_c)  # AGREGUE LAS VENTAS DE LAS PROMOS
    else:
        print("Opción no válida. Intente de nuevo.")
