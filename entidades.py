from abc import ABC, abstractmethod

from excepciones import DatosInvalidosError


class EntidadSistema(ABC):
    # clase general para entidades del sistema

    @abstractmethod
    def mostrar_informacion(self):
        pass


class Cliente(EntidadSistema):
    # representa un cliente de la empresa Software FJ

    def __init__(self, nombre, identificacion, correo):
        self.__nombre = ""
        self.__identificacion = ""
        self.__correo = ""

        self.nombre = nombre
        self.identificacion = identificacion
        self.correo = correo

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        # se valida que el nombre no venga vacio
        if not valor or valor.strip() == "":
            raise DatosInvalidosError("El nombre del cliente no puede estar vacio.")
        self.__nombre = valor.strip()

    @property
    def identificacion(self):
        return self.__identificacion

    @identificacion.setter
    def identificacion(self, valor):
        # la identificacion debe existir y tener solo numeros
        if not valor or valor.strip() == "":
            raise DatosInvalidosError("La identificacion no puede estar vacia.")
        if not valor.isdigit():
            raise DatosInvalidosError("La identificacion debe contener solo numeros.")
        self.__identificacion = valor

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        # validacion sencilla para no complicar el ejercicio
        if not valor or "@" not in valor:
            raise DatosInvalidosError("El correo debe contener el simbolo @.")
        self.__correo = valor.strip()

    def mostrar_informacion(self):
        return (
            f"Cliente: {self.nombre} | "
            f"Identificacion: {self.identificacion} | "
            f"Correo: {self.correo}"
        )
