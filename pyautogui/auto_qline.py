import pyautogui
import time

print("Switch to your QLine application...")
time.sleep(10)

pyautogui.write("Devananda")

pyautogui.press("tab")

pyautogui.write("TV")

pyautogui.press("tab")

pyautogui.press("enter")