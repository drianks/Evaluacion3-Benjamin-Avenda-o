from BilleteraDigital import BilleteraDigital
from Transferencia import Transferencia
from Venta import Venta
from Tienda import Tienda
from Tarjetas import TarjetaDebito, TarjetaCredito, CuentaCorriente

tienda = Tienda()
id_venta = 1

debito = TarjetaDebito(300000)
credito = TarjetaCredito(500000)
cuenta_corriente = CuentaCorriente()
billetera = BilleteraDigital(200000)
transferencia = Transferencia()

while True:
    print("\n===== TIENDA ONLINE (CLP) =====")
    print("1. Registrar venta")
    print("2. Ver reporte")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        monto = int(input("Ingrese monto de la venta (CLP): "))

        print("\nMedio de pago:")
        print("1. Tarjeta Débito")
        print("2. Tarjeta Crédito")
        print("3. Cuenta Corriente")
        print("4. Transferencia")
        print("5. Billetera Digital")

        medio_op = input("Seleccione medio: ")

        if medio_op == "1":
            medio = debito
        elif medio_op == "2":
            medio = credito
        elif medio_op == "3":
            medio = cuenta_corriente
        elif medio_op == "4":
            medio = transferencia
        elif medio_op == "5":
            medio = billetera
        else:
            print("Opción inválida.")
            continue

        aprobado, recargo = medio.procesar_pago(monto)

        if aprobado:
            venta = Venta(id_venta, monto, medio.get_nombre(), recargo)
            tienda.registrar_venta(venta)
            print("Venta registrada.")
            print("Comprobante", venta.get_comprobante())
            id_venta += 1
        else:
            print("Pago rechazado.")

    elif opcion == "2":
        tienda.generar_reporte()

    elif opcion == "3":
        print("Saliendo del sistema.")
        break

    else:
        print("Opción inválida.")