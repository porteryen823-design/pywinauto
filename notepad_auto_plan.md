# Notepad++ 自動化程式設計計劃

## 需求分析
- 啟動 Notepad++ 應用程式
- 將 Notepad++ 視窗移動到延伸螢幕（主螢幕左側）
- 使用 pyautogui 和 pygetwindow 實現自動化

## 技術規格

### 依賴套件
```python
import subprocess
import time
import pygetwindow as gw
import pyautogui
import os
```

### 螢幕配置
- 延伸螢幕位於主螢幕左側
- 使用 `pyautogui.size()` 獲取主螢幕尺寸
- 延伸螢幕座標：`(-screen_width, 0)`

### Notepad++ 安裝路徑
嘗試以下預設路徑：
1. `C:\Program Files\Notepad++\notepad++.exe`
2. `C:\Program Files (x86)\Notepad++\notepad++.exe`

### 程式流程
```mermaid
graph TD
    A[開始] --> B[獲取螢幕解析度]
    B --> C[計算延伸螢幕座標]
    C --> D[啟動 Notepad++]
    D --> E[等待視窗載入]
    E --> F[尋找 Notepad++ 視窗]
    F --> G[移動視窗到延伸螢幕]
    G --> H[完成]
```

## 完整程式碼

```python
import subprocess
import time
import pygetwindow as gw
import pyautogui
import os

def get_screen_info():
    """獲取螢幕資訊並計算延伸螢幕位置"""
    screen_width, screen_height = pyautogui.size()
    extended_screen_x = -screen_width  # 延伸螢幕在主螢幕左側
    extended_screen_y = 0
    return extended_screen_x, extended_screen_y, screen_width, screen_height

def find_notepadpp_path():
    """尋找 Notepad++ 安裝路徑"""
    possible_paths = [
        r"C:\Program Files\Notepad++\notepad++.exe",
        r"C:\Program Files (x86)\Notepad++\notepad++.exe"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    
    return None

def launch_notepadpp(exe_path):
    """啟動 Notepad++"""
    try:
        subprocess.Popen(exe_path)
        print(f"已啟動 Notepad++: {exe_path}")
        return True
    except Exception as e:
        print(f"啟動 Notepad++ 失敗: {e}")
        return False

def find_notepadpp_window():
    """尋找 Notepad++ 視窗"""
    max_attempts = 10
    for attempt in range(max_attempts):
        windows = gw.getWindowsWithTitle('Notepad++')
        for window in windows:
            if 'Notepad++' in window.title:
                return window
        time.sleep(0.5)  # 等待 0.5 秒再試
    
    return None

def main():
    """主程式"""
    print("開始執行 Notepad++ 自動化程式")
    
    # 1. 獲取螢幕資訊
    extended_screen_x, extended_screen_y, screen_width, screen_height = get_screen_info()
    print(f"主螢幕尺寸: {screen_width}x{screen_height}")
    print(f"延伸螢幕位置: ({extended_screen_x}, {extended_screen_y})")
    
    # 2. 尋找 Notepad++ 路徑
    notepadpp_path = find_notepadpp_path()
    if not notepadpp_path:
        print("錯誤: 找不到 Notepad++ 安裝路徑")
        return
    
    print(f"找到 Notepad++ 路徑: {notepadpp_path}")
    
    # 3. 啟動 Notepad++
    if not launch_notepadpp(notepadpp_path):
        return
    
    # 4. 等待視窗載入
    time.sleep(2)
    
    # 5. 尋找 Notepad++ 視窗
    notepadpp_window = find_notepadpp_window()
    if not notepadpp_window:
        print("錯誤: 找不到 Notepad++ 視窗")
        return
    
    print(f"找到 Notepad++ 視窗: {notepadpp_window.title}")
    
    # 6. 移動視窗到延伸螢幕
    try:
        notepadpp_window.moveTo(extended_screen_x, extended_screen_y)
        print(f"已將 Notepad++ 移動到延伸螢幕: ({extended_screen_x}, {extended_screen_y})")
    except Exception as e:
        print(f"移動視窗失敗: {e}")
        return
    
    print("Notepad++ 自動化程式執行完成")

if __name__ == "__main__":
    main()
```

## 測試計劃
1. 確認 pyautogui 和 pygetwindow 套件已安裝
2. 測試螢幕解析度偵測功能
3. 測試 Notepad++ 路徑尋找功能
4. 測試視窗偵測和移動功能
5. 完整端到端測試

## 錯誤處理
- 路徑不存在錯誤
- 視窗找不到錯誤
- 移動視窗失敗錯誤
- 超時處理機制