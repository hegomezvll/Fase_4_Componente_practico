from abc import ABC, abstractmethod

from excepciones import DatosInvalidosError, ServicioNoDisponibleError


class Servicio(ABC):
    # clase abstracta para todos los servicios de Software FJ

    def __init__(self, nombre, precio_base, disponible=True):
        if not nombre or nombre.strip() == "":
            raise DatosInvalidosError("El nombre del servicio no puede estar vacio.")
        if precio_base <= 0:
            raise DatosInvalidosError("El precio base debe ser mayor que cero.")

        self.nombre = nombre.strip()
        self.precio_base = precio_base
        self.disponible = disponible

    def validar_disponibilidad(self):
        # si el servicio no esta disponible, no se debe reservar
        if not self.disponible:
            raise ServicioNoDisponibleError(
                f"El servicio {self.nombre} no se encuentra disponible."
            )

    def calcular_costo(self, duracion, descuento=0, impuesto=0):
        # calcula el costo usando parametros opcionales
        # esto simula sobrecarga:
        # calcular_costo(duracion)
        # calcular_costo(duracion, descuento)
        # calcular_costo(duracion, descuento, impuesto)
        if duracion <= 0:
            raise DatosInvalidosError("La duracion debe ser mayor que cero.")
        if descuento < 0 or descuento > 100:
            raise DatosInvalidosError("El descuento debe estar entre 0 y 100.")
        if impuesto < 0:
            raise DatosInvalidosError("El impuesto no puede ser negativo.")

        subtotal = self._calcular_subtotal(duracion)
        valor_descuento = subtotal * (descuento / 100)
        total = subtotal - valor_descuento
        valor_impuesto = total * (impuesto / 100)
        return total + valor_impuesto

    @abstractmethod
    def _calcular_subtotal(self, duracion):
        pass

    @abstractmethod
    def descripcion(self):
        pass

    @abstractmethod
    def validar_parametros(self):
        pass


class ReservaSala(Servicio):
    # servicio para reservar salas

    def __init__(self, nombre, capacidad, precio_por_hora, disponible=True):
        self.capacidad = capacidad
        super().__init__(nombre, precio_por_hora, disponible)
        self.validar_parametros()

    def validar_parametros(self):
        if self.capacidad <= 0:
            raise DatosInvalidosError("La capacidad de la sala debe ser mayor que cero.")

    def _calcular_subtotal(self, duracion):
        # aqui se calcula el valor de la reserva de sala
        return self.precio_base * duracion

    def descripcion(self):
        return (
            f"Sala: {self.nombre} | "
            f"Capacidad: {self.capacidad} personas | "
            f"Precio por hora: {self.precio_base}"
        )


class AlquilerEquipo(Servicio):
    # servicio para alquilar equipos

    def __init__(self, nombre, tipo_equipo, precio_por_dia, disponible=True):
        self.tipo_equipo = tipo_equipo
        super().__init__(nombre, precio_por_dia, disponible)
        self.validar_parametros()

    def validar_parametros(self):
        if not self.tipo_equipo or self.tipo_equipo.strip() == "":
            raise DatosInvalidosError("El tipo de equipo no puede estar vacio.")

    def _calcular_subtotal(self, duracion):
        # aqui se calcula el valor del alquiler del equipo
        return self.precio_base * duracion

    def descripcion(self):
        return (
            f"Equipo: {self.nombre} | "
            f"Tipo: {self.tipo_equipo} | "
            f"Precio por dia: {self.precio_base}"
        )


class AsesoriaEspecializada(Servicio):
    # servicio para asesorias especializadas

    def __init__(self, nombre, area, precio_por_hora, disponible=True):
        self.area = area
        super().__init__(nombre, precio_por_hora, disponible)
        self.validar_parametros()

    def validar_parametros(self):
        if not self.area or self.area.strip() == "":
            raise DatosInvalidosError("El area de asesoria no puede estar vacia.")

    def _calcular_subtotal(self, duracion):
        # aqui se calcula el valor de la asesoria
        return self.precio_base * duracion

    def descripcion(self):
        return (
            f"Asesoria: {self.nombre} | "
            f"Area: {self.area} | "
            f"Precio por hora: {self.precio_base}"
        )
