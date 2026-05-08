# Sistema Integral de Gestión de Clientes, Servicios y Reservas

Sistema orientado a objetos desarrollado en Python para gestionar clientes, servicios y reservas de la empresa Software FJ. El sistema maneja tres tipos de servicios: reserva de salas, alquiler de equipos y asesorías especializadas.

## Características principales

- Gestión de clientes con validación de datos
- Tres tipos de servicios con cálculo de costos, descuentos e impuestos
- Sistema de reservas con confirmación, cancelación y procesamiento
- Manejo robusto de excepciones personalizadas
- Registro de eventos y errores en archivo de logs

## Cómo ejecutar

```bash
python main.py
```

Al ejecutarse se simulan 10 operaciones completas que demuestran el funcionamiento del sistema ante casos válidos e inválidos.

## Archivos del proyecto

- `exceptions.py` — Excepciones personalizadas
- `client.py` — Clase Cliente
- `service.py` — Servicios especializados
- `reservation.py` — Clase Reserva
- `logger.py` — Sistema de logs
- `system.py` — Sistema principal
- `main.py` — Operaciones de prueba
