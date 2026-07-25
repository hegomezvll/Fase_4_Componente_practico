class DatosInvalidosError(Exception):
    # error para datos vacios, negativos o mal escritos
    pass


class ServicioNoDisponibleError(Exception):
    # error para servicios que no pueden reservarse
    pass


class ReservaInvalidaError(Exception):
    # error para reservas con datos incorrectos
    pass


class OperacionNoPermitidaError(Exception):
    # error para acciones que no se pueden realizar
    pass
