from entidades import Cliente
from excepciones import OperacionNoPermitidaError, ReservaInvalidaError
from servicios import Servicio


class Reserva:
    # relaciona un cliente con un servicio y controla su estado

    def __init__(self, cliente, servicio, duracion):
        if not isinstance(cliente, Cliente):
            raise ReservaInvalidaError("La reserva debe tener un cliente valido.")
        if not isinstance(servicio, Servicio):
            raise ReservaInvalidaError("La reserva debe tener un servicio valido.")
        if duracion <= 0:
            raise ReservaInvalidaError("La duracion de la reserva debe ser mayor que cero.")

        servicio.validar_disponibilidad()

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "creada"

    def confirmar(self):
        # confirma una reserva creada
        if self.estado != "creada":
            raise OperacionNoPermitidaError(
                "Solo se pueden confirmar reservas en estado creada."
            )
        self.estado = "confirmada"

    def cancelar(self):
        # cancela una reserva creada o confirmada
        if self.estado == "cancelada":
            raise OperacionNoPermitidaError("La reserva ya estaba cancelada.")
        if self.estado == "procesada":
            raise OperacionNoPermitidaError("No se puede cancelar una reserva procesada.")
        self.estado = "cancelada"

    def procesar(self, descuento=0, impuesto=0):
        # procesa la reserva y calcula su costo final
        if self.estado != "confirmada":
            raise OperacionNoPermitidaError(
                "La reserva debe estar confirmada antes de procesarse."
            )

        costo = self.servicio.calcular_costo(self.duracion, descuento, impuesto)
        self.estado = "procesada"
        return costo

    def mostrar_resumen(self):
        return (
            f"Reserva | Cliente: {self.cliente.nombre} | "
            f"Servicio: {self.servicio.nombre} | "
            f"Duracion: {self.duracion} | Estado: {self.estado}"
        )
