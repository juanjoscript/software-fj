from exceptions import InvalidDataError
from logger import log_event
from client import Client
from reservation import Reservation

# Clase principal que administra clientes, servicios y reservaciones
class System:
    def __init__(self):
        # Inicializa las listas de almacenamiento del sistema
        self.__clients = []
        self.__services = []
        self.__reservations = []
        
    def register_client(self, name, email, phone):
        # Intenta crear un cliente y agregarlo al sistema, manejando errores
        try:
            client = Client(name, email, phone)
            self.__clients.append(client)
        
        except InvalidDataError as e:
            log_event(f"Failed to register client: {e}", level="ERROR")
            print(f"Error registering client: {e}")
        
        else:
            log_event(f"Registered new client: {client.name}")
            print(f"Client '{client.name}' registered successfully.")
            
    def register_service(self, service):
        try:
            if service in self.__services:
                raise InvalidDataError("Service already registered.")
            self.__services.append(service)
        
        except InvalidDataError as e:
            log_event(f"Failed to register service: {e}", level="ERROR")
            print(f"Error registering service: {e}")
            
        else:
            log_event(f"Registered new service: {service.describe()}")
            print(f"Service '{service.describe()}' registered successfully.")
            
    def create_reservation(self, client, service, duration):
        try:
            if client not in self.__clients:
                raise InvalidDataError("Client is not registered.")
            if service not in self.__services:
                raise InvalidDataError("Service is not registered.")
            reservation = Reservation(client, service, duration)
            self.__reservations.append(reservation)
        
        except InvalidDataError as e:
            log_event(f"Failed to create reservation: {e}", level="ERROR")
            print(f"Error creating reservation: {e}")
        
        else:
            log_event(f"Created new reservation for client: {client.name} - Service: {service.describe()}")
            print(f"Reservation created for '{client.name}' - Service: {service.describe()}")
            
    
    def get_clients(self):
        return self.__clients
    
    def get_services(self):
        return self.__services
    
    def get_reservations(self):
        return self.__reservations