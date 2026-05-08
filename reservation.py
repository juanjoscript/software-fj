from exceptions import InvalidReservationError, ServiceNotAvailableError
from logger import log_event

# Representa una reservación hecha por un cliente para un servicio específico
class Reservation:
    def __init__(self, client, service, duration, state="pending"):
        # Asocia cliente, servicio, duración y estado inicial
        self.client = client
        self.service = service
        self.duration = duration
        self.state = state
        
        
    def confirm(self):
        # Cambia el estado de la reservación a confirmada si está pendiente
        try:
            if self.state != "pending":
                raise InvalidReservationError("Only pending reservations can be confirmed.")
            self.state = "confirmed" 
        
        except InvalidReservationError as e:
            print(f"Error confirming reservation: {e}")
        
        else: 
            print("Reservation confirmed successfully.")
            
    def cancel(self):
        try:
            if self.state == "canceled":
                raise InvalidReservationError("Reservation is already canceled.")
            self.state = "canceled"
        
        except InvalidReservationError as e:
            print(f"Error canceling reservation: {e}")
        
        else: 
            print("Reservation canceled successfully.")
            
    def process(self, discount=0, tax=0.19):
        try:
            if self.state != "confirmed":
                raise InvalidReservationError("Only confirmed reservations can be processed.")
            cost = self.service.calculate_cost(discount, tax)
            self.state = "processed"
            return cost
    
        except (InvalidReservationError, ServiceNotAvailableError) as e:
            print(f"Error processing reservation: {e}")
            return None

        finally:
            log_event(f"Attempted to process reservation for {self.client.name} - State: {self.state}")
            print(f"[LOG] Attempted to process reservation for {self.client.name} - State: {self.state}")