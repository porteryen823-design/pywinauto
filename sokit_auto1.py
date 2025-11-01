import subprocess
import time
import pygetwindow as gw
import pyautogui
import pyperclip
import os

# 1. 啟動第一個應用程式
exe_path = r"C:\00Source2\sokit-1.3-win32-TCPTools\sokit.exe"
subprocess.Popen(exe_path)

# 2. 等待視窗出現（可視情況調整等待時間）
time.sleep(2)

# 3. 嘗試找到第一個視窗
window1 = None
for w in gw.getWindowsWithTitle('sokit'):
    if w.title.lower().startswith('sokit'):
        window1 = w
        break

if window1:
    # 4. 將第一個視窗移動到 (0, 0)
    window1.moveTo(0, 0)
    print("第一個視窗已移動到 (0, 0)")
else:
    print("找不到第一個 sokit 視窗")

# 移動到座標 (150, 107)，選取 edit，清除內容並貼上文字 "127.0.0.1"
pyautogui.moveTo(150, 107)
pyautogui.click()
pyautogui.sleep(1)
pyautogui.hotkey('ctrl', 'a')  # 全選
pyautogui.press('delete')      # 刪除
pyautogui.sleep(1)
pyperclip.copy('127.0.0.1')         # 複製到剪貼簿
pyautogui.hotkey('ctrl', 'v')  # 貼上
pyautogui.sleep(1)

# 移動到座標 (288, 107)，選取 edit，清除內容並貼上文字 "5299"
pyautogui.moveTo(288, 107)
pyautogui.click()
pyautogui.sleep(1)
pyautogui.hotkey('ctrl', 'a')  # 全選
pyautogui.press('delete')      # 刪除
pyautogui.sleep(1)
pyperclip.copy('5299')         # 複製到剪貼簿
pyautogui.hotkey('ctrl', 'v')  # 貼上
pyautogui.sleep(1)


# 移動到座標 (150, 140)，選取 edit，清除內容並貼上文字 "127.0.0.1"
pyautogui.moveTo(150, 140)
pyautogui.click()
pyautogui.sleep(1)
pyautogui.hotkey('ctrl', 'a')  # 全選
pyautogui.press('delete')      # 刪除
pyautogui.sleep(1)
pyperclip.copy('127.0.0.1')         # 複製到剪貼簿
pyautogui.hotkey('ctrl', 'v')  # 貼上
pyautogui.sleep(1)

# 移動到座標 (288, 107)，選取 edit，清除內容並貼上文字 "5299"
pyautogui.moveTo(288, 140)
pyautogui.click()
pyautogui.sleep(1)
pyautogui.hotkey('ctrl', 'a')  # 全選
pyautogui.press('delete')      # 刪除
pyautogui.sleep(1)
pyperclip.copy('5299')         # 複製到剪貼簿
pyautogui.hotkey('ctrl', 'v')  # 貼上
pyautogui.sleep(1)


# 移動到座標 (386, 107) 並點擊滑鼠左鍵
pyautogui.moveTo(386, 107)
pyautogui.click()
pyautogui.sleep(1)