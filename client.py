from exceptions import InvalidDataError

# Clase cliente que representa a un cliente del sistema
class Client:
    def __init__(self, name, email, phone):
        # Inicializa un cliente con nombre, email y teléfono, e invoca la validación
        self.__name = name
        self.__email = email
        self.__phone = phone
        self.__validate()
        
    def __validate(self):
        # Verifica que los datos del cliente sean correctos y válidos
        if not self.__name or not self.__email or not self.__phone:
            raise InvalidDataError("All fields are required.")
        
        if "@" not in self.__email:
            raise InvalidDataError("The email address is not valid.")
        
        if not self.__phone.isdigit() or len(self.__phone) < 7:
            raise InvalidDataError("The phone number is not valid.")
      
    @property
    def name(self):
        return self.__name
        
    @property
    def email(self):
        return self.__email
        
    @property
    def phone(self):
        return self.__phone
        
    
    
    def __str__(self):
        return f"Client(name={self.__name}, email={self.__email}, phone={self.__phone})"