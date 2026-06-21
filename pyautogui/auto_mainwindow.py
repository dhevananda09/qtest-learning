import pyautogui
import time

time.sleep(5)

pyautogui.write("this is an automated text")

time.sleep(2)

pyautogui.moveTo(595, 267, duration=1)  # quit button coordinates
pyautogui.click()