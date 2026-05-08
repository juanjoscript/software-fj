class Base(Exception):
    # Clase base para todas las excepciones personalizadas
    pass

# Cliente
class InvalidDataError(Base):
    # Excepción para datos no válidos
    pass

# Servicio
class ServiceNotAvailableError(Base):
    # Excepción para servicio no disponible
    pass

class InvalidParameterError(Base):
    # Excepción para parámetros no válidos
    pass

# Reservacion

class InvalidReservationError(Base):
    # Excepción para reservaciones no válidas
    pass

class AvailabilityError(Base):
    # Excepción para problemas de disponibilidad
    pass

# Sistema

class LogWriterError(Base):
    # Excepción para errores en el sistema de escritura de logs
    pass