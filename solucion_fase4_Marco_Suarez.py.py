# =================================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# DESARROLLADO POR: Marco Tulio Suarez Obando
# PROYECTO: Convertidor de Datos con Gestión de Errores (Fase 4)
# =================================================================

class ConvertidorDatos:
    def __init__(self):
        # Tasa de conversión: 1 Gigabyte = 1024 Megabytes
        self.FACTOR_CONVERSION = 1024

    def gb_a_mb(self, cantidad_gb):
        """
        Convierte GB a MB con manejo de excepciones para robustez.
        """
        try:
            # Intentamos la conversión. Si el usuario mete texto, saltará ValueError.
            valor = float(cantidad_gb)
            
            # Validación lógica: No existen Gigabytes negativos en almacenamiento
            if valor < 0:
                raise ValueError("La cantidad no puede ser negativa.")
            
            resultado = valor * self.FACTOR_CONVERSION
            return f"{valor} GB equivalen a {resultado:.2f} MB"

        except ValueError as e:
            return f"ERROR DE DATOS: '{cantidad_gb}' no es válido. (Detalle: {e})"
        except Exception as e:
            return f"ERROR CRÍTICO: Ha ocurrido un fallo inesperado: {e}"

# --- Bloque de validación de la actividad ---
if __name__ == "__main__":
    # Instancia de la clase creada por Marco Suarez
    app = ConvertidorDatos()
    
    print("=== SISTEMA DE CONVERSIÓN - MARCO TULIO SUAREZ ===")
    
    # PRUEBA 1: Funcionamiento correcto
    print("\nPRUEBA 1 (Dato correcto):")
    print(app.gb_a_mb(16)) # Ejemplo con 16GB
    
    # PRUEBA 2: Robustez ante texto (Error de usuario)
    print("\nPRUEBA 2 (Error de tipo):")
    print(app.gb_a_mb("dieciséis"))
    
    # PRUEBA 3: Estabilidad ante valores lógicos incorrectos
    print("\nPRUEBA 3 (Error lógico):")
    print(app.gb_a_mb(-5))

    input("\nEjecución finalizada. Presiona Enter para cerrar...")