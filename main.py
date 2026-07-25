import io
import logging
import tkinter as tk
from contextlib import redirect_stdout
from pathlib import Path

from entidades import Cliente
from excepciones import (
    DatosInvalidosError,
    OperacionNoPermitidaError,
    ReservaInvalidaError,
    ServicioNoDisponibleError,
)
from reserva import Reserva
from servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala


RUTA_LOG = Path("logs") / "eventos.log"
RUTA_LOG.parent.mkdir(exist_ok=True)

logging.basicConfig(
    filename=RUTA_LOG,
    filemode="w",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def mostrar_titulo(numero, texto):
    print(f"\nPRUEBA {numero}: {texto}")


def registrar_evento(mensaje):
    logging.info(mensaje)


def registrar_error(mensaje):
    logging.error(mensaje)


def convertir_precio(texto):
    # convierte un texto a numero y encadena el error si falla
    try:
        return float(texto)
    except ValueError as error:
        raise DatosInvalidosError("El precio debe ser un numero valido.") from error


def crear_cliente(nombre, identificacion, correo):
    cliente = Cliente(nombre, identificacion, correo)
    registrar_evento(f"Cliente creado: {cliente.mostrar_informacion()}")
    return cliente


def ejecutar_pruebas():
    clientes = []
    servicios = []
    reservas = []

    mostrar_titulo(1, "registro de cliente correcto")
    try:
        cliente = crear_cliente("Cliente Uno", "1001", "cliente1@correo.com")
    except DatosInvalidosError as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    else:
        clientes.append(cliente)
        print("Resultado correcto:", cliente.mostrar_informacion())
    finally:
        print("La prueba 1 finalizo y el programa continua.")

    mostrar_titulo(2, "cliente con identificacion vacia")
    try:
        cliente = crear_cliente("Cliente Dos", "", "cliente2@correo.com")
        clientes.append(cliente)
    except DatosInvalidosError as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 2 finalizo y el programa continua.")

    mostrar_titulo(3, "cliente con correo incorrecto")
    try:
        cliente = crear_cliente("Cliente Tres", "1003", "correo-invalido")
        clientes.append(cliente)
    except DatosInvalidosError as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 3 finalizo y el programa continua.")

    mostrar_titulo(4, "creacion correcta de servicios")
    try:
        sala = ReservaSala("Sala Principal", 20, 50000)
        equipo = AlquilerEquipo("Video Beam", "Proyector", 80000)
        asesoria = AsesoriaEspecializada("Asesoria Python", "Programacion", 90000)
    except DatosInvalidosError as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    else:
        servicios.extend([sala, equipo, asesoria])
        for servicio in servicios:
            print("Servicio creado:", servicio.descripcion())
            registrar_evento(f"Servicio creado: {servicio.descripcion()}")
    finally:
        print("La prueba 4 finalizo y el programa continua.")

    mostrar_titulo(5, "servicio invalido con precio negativo")
    try:
        servicio = ReservaSala("Sala Incorrecta", 10, -20000)
        servicios.append(servicio)
    except DatosInvalidosError as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 5 finalizo y el programa continua.")

    mostrar_titulo(6, "encadenamiento de excepciones al convertir precio")
    try:
        precio = convertir_precio("valor-no-numerico")
        servicio = AlquilerEquipo("Equipo Prueba", "Computador", precio)
        servicios.append(servicio)
    except DatosInvalidosError as error:
        print(f"Error controlado: {error}")
        registrar_error(f"{error} | Se uso encadenamiento de excepciones.")
    finally:
        print("La prueba 6 finalizo y el programa continua.")

    mostrar_titulo(7, "polimorfismo al calcular costos de servicios")
    try:
        if not servicios:
            raise ServicioNoDisponibleError("No hay servicios disponibles para calcular.")

        for servicio in servicios:
            # cada servicio responde a calcular_costo de forma propia
            costo = servicio.calcular_costo(2)
            print(f"{servicio.nombre}: costo por 2 unidades = {costo}")
            registrar_evento(f"Costo calculado para {servicio.nombre}: {costo}")
    except (DatosInvalidosError, ServicioNoDisponibleError) as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 7 finalizo y el programa continua.")

    mostrar_titulo(8, "reserva exitosa, confirmacion y procesamiento")
    try:
        reserva = Reserva(clientes[0], servicios[0], 3)
        registrar_evento(f"Reserva creada: {reserva.mostrar_resumen()}")

        reserva.confirmar()
        registrar_evento(f"Reserva confirmada: {reserva.mostrar_resumen()}")

        total = reserva.procesar(descuento=10, impuesto=19)
        reservas.append(reserva)
        registrar_evento(f"Reserva procesada con costo final: {total}")
    except (IndexError, ReservaInvalidaError, OperacionNoPermitidaError) as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    else:
        print("Reserva procesada correctamente.")
        print(reserva.mostrar_resumen())
        print(f"Costo final con descuento e impuesto: {total}")
    finally:
        print("La prueba 8 finalizo y el programa continua.")

    mostrar_titulo(9, "reserva con servicio no disponible")
    try:
        servicio_no_disponible = ReservaSala("Sala Cerrada", 15, 40000, disponible=False)
        reserva = Reserva(clientes[0], servicio_no_disponible, 2)
        reservas.append(reserva)
    except (ServicioNoDisponibleError, ReservaInvalidaError, DatosInvalidosError) as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 9 finalizo y el programa continua.")

    mostrar_titulo(10, "procesar una reserva sin confirmar")
    try:
        reserva = Reserva(clientes[0], servicios[1], 1)
        registrar_evento(f"Reserva creada: {reserva.mostrar_resumen()}")
        total = reserva.procesar()
        reservas.append(reserva)
        print(f"Costo final: {total}")
    except (ReservaInvalidaError, OperacionNoPermitidaError) as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 10 finalizo y el programa continua.")

    mostrar_titulo(11, "cancelar dos veces la misma reserva")
    try:
        reserva = Reserva(clientes[0], servicios[2], 1)
        reserva.cancelar()
        registrar_evento(f"Reserva cancelada: {reserva.mostrar_resumen()}")
        reserva.cancelar()
    except (ReservaInvalidaError, OperacionNoPermitidaError) as error:
        print(f"Error controlado: {error}")
        registrar_error(str(error))
    finally:
        print("La prueba 11 finalizo y el programa continua.")

    print("\nRESUMEN FINAL")
    print(f"Clientes validos guardados: {len(clientes)}")
    print(f"Servicios validos guardados: {len(servicios)}")
    print(f"Reservas procesadas guardadas: {len(reservas)}")
    print("Revise el archivo logs/eventos.log para ver eventos y errores registrados.")


class InterfazSistema:
    # interfaz grafica sencilla para ejecutar las pruebas del sistema

    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Sistema de Gestion - Software FJ")
        self.ventana.geometry("900x620")
        self.ventana.minsize(760, 520)

        self.crear_interfaz()

    def crear_interfaz(self):
        # crea los elementos principales de la ventana
        titulo = tk.Label(
            self.ventana,
            text="Sistema Integral de Gestion de Clientes, Servicios y Reservas",
            font=("Arial", 15, "bold"),
        )
        titulo.pack(pady=8)

        descripcion = tk.Label(
            self.ventana,
            text="Fase 4 - Componente practico | Empresa Software FJ",
            font=("Arial", 10),
        )
        descripcion.pack(pady=2)

        marco_botones = tk.Frame(self.ventana)
        marco_botones.pack(pady=8)

        tk.Button(
            marco_botones,
            text="Ejecutar pruebas",
            width=18,
            command=self.ejecutar_pruebas_en_pantalla,
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            marco_botones,
            text="Ver log",
            width=18,
            command=self.mostrar_log,
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            marco_botones,
            text="Limpiar salida",
            width=18,
            command=self.limpiar_salida,
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            marco_botones,
            text="Salir",
            width=18,
            command=self.ventana.destroy,
        ).grid(row=0, column=3, padx=5)

        marco_salida = tk.Frame(self.ventana)
        marco_salida.pack(fill="both", expand=True, padx=12, pady=8)

        self.texto_salida = tk.Text(marco_salida, wrap="word", font=("Consolas", 10))
        self.texto_salida.pack(side="left", fill="both", expand=True)

        scroll = tk.Scrollbar(marco_salida, command=self.texto_salida.yview)
        scroll.pack(side="right", fill="y")
        self.texto_salida.config(yscrollcommand=scroll.set)

        self.escribir(
            "Presione 'Ejecutar pruebas' para simular las operaciones solicitadas.\n"
            "Los eventos y errores se guardaran en logs/eventos.log.\n"
        )

    def escribir(self, texto):
        # muestra texto en el cuadro de salida
        self.texto_salida.insert(tk.END, texto)
        self.texto_salida.see(tk.END)

    def limpiar_salida(self):
        # limpia el cuadro de salida
        self.texto_salida.delete("1.0", tk.END)

    def ejecutar_pruebas_en_pantalla(self):
        # ejecuta las pruebas y captura su salida para mostrarla en la ventana
        self.limpiar_salida()

        salida = io.StringIO()
        with redirect_stdout(salida):
            ejecutar_pruebas()

        self.escribir(salida.getvalue())

    def mostrar_log(self):
        # muestra el contenido del archivo de log
        self.limpiar_salida()

        if not RUTA_LOG.exists():
            self.escribir("El archivo logs/eventos.log aun no existe.\n")
            return

        self.escribir(RUTA_LOG.read_text(encoding="utf-8"))

    def ejecutar(self):
        # inicia la ventana principal
        self.ventana.mainloop()


if __name__ == "__main__":
    app = InterfazSistema()
    app.ejecutar()
