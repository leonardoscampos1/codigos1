import pyautogui
import time
# Captura a posição atual do mouse
time.sleep(5)  # Tempo para você posicionar o mouse onde deseja
posicao_mouse = pyautogui.position()
print(f"A posição atual do mouse é: {posicao_mouse}")
# Você pode usar essa posição para clicar em um local específico