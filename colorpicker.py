import pyautogui
import time
import pyperclip

time.sleep(3) #3 seconds timer

x, y = pyautogui.position() #grabs cursor coords
color = pyautogui.pixel(x, y) #grabs pixel of the color from cursor coords
pyperclip.copy(color) #copies rgb value to clipboard

print(f"The color at {x},{y} is rgb{color}. Already copied to clipboard")
