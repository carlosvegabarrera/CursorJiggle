import pyautogui
import time
import os

def mostrar_banner():
    # El logo en formato ASCII Art
    banner = r"""
    #########################################
    ##                                     ##
    ##    _____                            ##
    ##   / ____|                           ##
    ##  | |     _   _ _ __ ___  ___  _ __  ##
    ##  | |    | | | | '__/ __|/ _ \| '__| ##
    ##  | |____| |_| | |  \__ \ (_) | |    ##
    ##   \_____|\__,_|_|  |___/\___/|_|    ##
    ##                                     ##
    ##          CURSOR JIGGLER             ##
    #########################################
    """
    print(banner)

def mantener_sesion_activa(intervalo=10):

    os.system('cls' if os.name == 'nt' else 'clear')

    mostrar_banner()
    print(" > Estado: ACTIVO")
    print(" > Intervalo: {} segundos".format(intervalo))
    print(" > Descripción: Simula actividad del mouse para evitar que la sesión se bloquee.")
    print(" > Recomendación: Posiciona el cursor en una ubicación donde no afecte hacer clic.")
    print("\nPresiona Ctrl+C o cierra la ventana para detener...\n")
    
    try:
        while True:
            # 1. Mueve el cursor un poco (opcional)
            pyautogui.moveRel(15, 0)
            
            # 2. Simula el clic izquierdo en la posición actual
            pyautogui.click() 
            
            # Regresa el cursor a su sitio
            pyautogui.moveRel(-15, 0)
            
            time.sleep(intervalo)
    except KeyboardInterrupt:
        print("\nDetenido.")

if __name__ == "__main__":
    mantener_sesion_activa()
