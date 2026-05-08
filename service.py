from abc import ABC, abstractmethod
from exceptions import ServiceNotAvailableError, InvalidParameterError

# Interfaz base para los servicios del sistema
class Service(ABC):
    
    @abstractmethod
    def calculate_cost(self):
        # Calcula y retorna el costo del servicio
        pass
    
    @abstractmethod
    def describe(self):
        # Retorna una descripción textual del servicio
        pass

# Servicio específico de reservación de habitaciones
class RoomReservation(Service):
    def __init__(self, room_type, nights, available=True):
        # Inicializa el tipo de habitación, noches y disponibilidad
        if nights <= 0:
            raise InvalidParameterError("Nights must be greater than 0.")
        
        if room_type not in ["single", "double", "suite"]:
            raise InvalidParameterError("Invalid room type.")
        
        self.room_type = room_type
        self.nights = nights
        self.available = available
        
    def calculate_cost(self, discount=0, tax=0.19):
        
        if not self.available:
            raise ServiceNotAvailableError("The room is not available.")
        rates = {
            "single": 50,
            "double": 80,
            "suite": 150
        }
        base = rates[self.room_type] * self.nights
        return base * (1 - discount) * (1 + tax)
    
    def describe(self):
        return f"Room Reservation: {self.room_type} for {self.nights} nights"

class EquipmentRental(Service):
    def __init__(self, equipment_type, hours, available=True):
        
        if hours <= 0:
            raise InvalidParameterError("Hours must be greater than 0.")
        
        if equipment_type not in ["projector", "sound_system", "microphone"]:
            raise InvalidParameterError("Invalid equipment type.")
        
        self.equipment_type = equipment_type
        self.hours = hours
        self.available = available
        
    def calculate_cost(self, discount=0, tax=0.19):
        if not self.available:
            raise ServiceNotAvailableError("The equipment is not available.")
        
        rates = {
            "projector": 20,
            "sound_system": 30,
            "microphone": 10
        }
        base = rates[self.equipment_type] * self.hours
        return base * (1 - discount) * (1 + tax)
    
    def describe(self):
        return f"Equipment Rental: {self.equipment_type} for {self.hours} hours"

class SpecializedConsultancy(Service):                                          
    def __init__(self, consultancy_type, hours, available=True):
        
        if hours <= 0:
            raise InvalidParameterError("Hours must be greater than 0.")
        
        if consultancy_type not in ["business", "technology", "marketing"]:
            raise InvalidParameterError("Invalid consultancy type.")
        
        self.consultancy_type = consultancy_type
        self.hours = hours
        self.available = available
        
    def calculate_cost(self, discount=0, tax=0.19):
        
        if not self.available:
            raise ServiceNotAvailableError("The consultancy service is not available.")
        
        rates = {
            "business": 100,
            "technology": 120,
            "marketing": 90
        }
        base = rates.get(self.consultancy_type, 0) * self.hours
        return base * (1 - discount) * (1 + tax)
    
    def describe(self):
        return f"Specialized Consultancy: {self.consultancy_type} for {self.hours} hours"

