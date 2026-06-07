import pyautogui
import time

Palabra = input("¿que palabra quieres?")
Tiempo = int(input("¿cuantas veces? (si quieres infinitas escribe 0)"))

time.sleep(5)
if Tiempo == 0:
 
 while True:
    pyautogui.write(Palabra)
    time.sleep(0.1)
    pyautogui.press("enter")
    time.sleep(0.2)
else:
   while Tiempo > 0:
      pyautogui.write(Palabra)
      time.sleep(0.1)
      pyautogui.press("enter")
      Tiempo = Tiempo -1
