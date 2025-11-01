import subprocess
import time
import pygetwindow as gw
import pyautogui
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

# 5. 啟動第二個應用程式
subprocess.Popen(exe_path)

# 6. 等待第二個視窗出現
time.sleep(2)

# 7. 嘗試找到第二個視窗（排除已找到的第一個）
windows = gw.getWindowsWithTitle('sokit')
window2 = None
for w in windows:
    if w.title.lower().startswith('sokit') and w != window1:
        window2 = w
        break

if window2:
    # 8. 將第二個視窗移動到 (600, 0)
    window2.moveTo(820, 0)
    print("第二個視窗已移動到 (820, 0)")
else:
    print("找不到第二個 sokit 視窗")