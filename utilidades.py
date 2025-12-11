import os # Proporciona funciones para interactuar con el sistema operativo.
# Permite acceder al sistema de archivos, ejecutar comandos del sistema, manejar rutas,
# Variables de entorno, procesos, etc.
import msvcrt # mvscrt (Microsoft Visual C Runtime library), exclusivo de Windows,
# que permite acceder a funciones del sistema como capturas de teclas 

def clrscr():
    """Funcion para limpia la pantalla de la consola."""
    # Ejecuta el comando adecuado segun el sistema operativo.
    os.system('cls' if os.name == 'nt' else 'clear')

def getch():
    """
    Muestra el mensaje en consola y pausa la ejecucion hasta que se presione cualquier tecla.
    Funcion unicamente en sistema windows.
    """
    print("Presione cualquier tecla para continuar...")
    msvcrt.getch()