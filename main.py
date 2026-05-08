from system import System
from service import RoomReservation, EquipmentRental, SpecializedConsultancy
from logger import log_event

# Script principal para probar el funcionamiento del sistema de gestión
system = System()

# Test de operaciones del sistema exitosas y manejo de errores
print("="*50)
print("OPERATION 1: Register a valid client")
print("="*50)
system.register_client("Juan Perez", "juan@email.com", "3001234567")

print("="*50)
print("OPERATION 2: Register another valid client")
print("="*50)
system.register_client("Maria Lopez", "maria@email.com", "3109876543")

print("="*50)
print("OPERATION 3: Register a valid service")
print("="*50)
room = RoomReservation("double", 3)
system.register_service(room)

print("="*50)
print("OPERATION 4: Create and confirm a reservation")
print("="*50)
juan = system.get_clients()[0]
system.create_reservation(juan, room, 3)
reservation = system.get_reservations()[0]
reservation.confirm()

print("="*50)
print("OPERATION 5: Process reservation with discount")
print("="*50)
cost = reservation.process(discount=0.10)
if cost:
    print(f"Reservation processed. Total cost: ${cost:.2f}")
    
    
# Test de operaciones con errores para validar manejo de excepciones

print("="*50)
print("OPERATION 6: Register a client with invalid email")
print("="*50)
system.register_client("Carlos Ruiz", "carlos-correo-invalido", "3201234567")

print("="*50)
print("OPERATION 7: Register a service with invalid parameters")
print("="*50)
try:
    from service import EquipmentRental
    bad_service = EquipmentRental("projector", -5)
except Exception as e:
    print(f"Error creating service: {e}")
    log_event(f"Failed to create service: {e}", level="ERROR")
    

print("="*50)
print("OPERATION 8: Create reservation with unregistered client")
print("="*50)
from client import Client
ghost_client = Client("Ghost User", "ghost@email.com", "3001111111")
system.create_reservation(ghost_client, room, 2)

print("="*50)
print("OPERATION 9: Confirm an already confirmed reservation")
print("="*50)
reservation.confirm()

print("="*50)
print("OPERATION 10: Process reservation with unavailable service")
print("="*50)
room2 = RoomReservation("suite", 2, available=False)
system.register_service(room2)
maria = system.get_clients()[1]
system.create_reservation(maria, room2, 2)
reservation2 = system.get_reservations()[1]
reservation2.confirm()
cost2 = reservation2.process()
if cost2 is None:
    print("Reservation could not be processed.")