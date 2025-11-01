import subprocess
import time
import pygetwindow as gw
import pyautogui
import os
import sys
from pywinauto import Application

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

def print_notepadpp_controls():
    """列出 Notepad++ 的控制項識別符"""
    try:
        # 連接到 Notepad++ 應用程式
        app = Application(backend='uia').connect(title_re=r'.*Notepad\+\+.*')
        main_window = app.window(title_re=r'.*Notepad\+\+.*')

        print("\n=== Notepad++ 控制項識別符 ===")
        
        # 設定編碼以避免字元錯誤
        import io
        from contextlib import redirect_stdout
        
        f = io.StringIO()
        with redirect_stdout(f):
            main_window.print_control_identifiers()
        
        output = f.getvalue()
        # 過濾掉無法編碼的字元
        try:
            # 嘗試使用 UTF-8 編碼
            output = output.encode('utf-8', errors='replace').decode('utf-8')
            print(output)
        except Exception:
            # 如果 UTF-8 失敗，使用 ASCII 替代
            output = output.encode('ascii', errors='replace').decode('ascii')
            print(output)
        
        print("=== 控制項列出完成 ===\n")
        return True
    except Exception as e:
        print(f"列出控制項失敗: {e}")
        return False

def create_and_save_markdown_file():
    """建立新檔案，寫入 markdown 內容並儲存"""
    try:
        # 連接到 Notepad++ 應用程式
        app = Application(backend='uia').connect(title_re=r'.*Notepad\+\+.*')
        main_window = app.window(title_re=r'.*Notepad\+\+.*')
        
        print("開始建立新檔案並寫入 markdown 內容...")
        
        # 建立新檔案 (Ctrl+N)
        main_window.type_keys('^n')
        time.sleep(1)
        
        # 寫入 markdown 內容
        markdown_content = """# 測試 Markdown 檔案

## 標題範例
這是一個測試的 markdown 檔案。

### 清單範例
- 項目 1
- 項目 2
- 項目 3

### 程式碼範例
```python
def hello_world():
    print("Hello, World!")
```

### 表格範例
| 欄位1 | 欄位2 | 欄位3 |
|-------|-------|-------|
| 資料1 | 資料2 | 資料3 |
| 資料4 | 資料5 | 資料6 |

---
*建立時間: {time}*
""".format(time=time.strftime("%Y-%m-%d %H:%M:%S"))
        
        # 貼上內容 (先複製到剪貼簿，然後貼上)
        import pyperclip
        pyperclip.copy(markdown_content)
        main_window.type_keys('^a')  # 全選 (確保清除可能存在的內容)
        main_window.type_keys('^v')  # 貼上
        time.sleep(1)
        
        # 儲存檔案 (Ctrl+S)
        main_window.type_keys('^s')
        time.sleep(2)
        
        # 使用更可靠的方式處理儲存對話框
        try:
            # 嘗試找到儲存對話框
            save_dialog = None
            for attempt in range(5):
                try:
                    save_dialog = app.window(title_re=r'.*Save As.*')
                    if save_dialog.exists():
                        break
                except:
                    pass
                time.sleep(0.5)

            if save_dialog and save_dialog.exists():
                file_path = r"C:\temp\testNote.md"

                # 確保目錄存在
                os.makedirs(os.path.dirname(file_path), exist_ok=True)

                # 清除現有內容並輸入完整路徑
                save_dialog.type_keys('^a')  # 全選
                save_dialog.type_keys('{DELETE}')  # 刪除
                time.sleep(0.5)

                # 輸入檔案路徑
                save_dialog.type_keys(file_path)
                time.sleep(1)

                # 按 Enter 鍵儲存
                save_dialog.type_keys('{ENTER}')
                time.sleep(2)

                print(f"檔案已儲存到: {file_path}")
            else:
                # 如果找不到對話框，嘗試直接使用鍵盤輸入
                print("使用鍵盤輸入模式儲存檔案...")
                file_path = r"C:\temp\testNote.md"

                # 確保目錄存在
                os.makedirs(os.path.dirname(file_path), exist_ok=True)

                # 模擬鍵盤輸入完整路徑
                pyautogui.typewrite(file_path, interval=0.05)
                time.sleep(0.5)
                pyautogui.press('enter')
                time.sleep(2)

                print(f"檔案已儲存到: {file_path}")

        except Exception as e:
            print(f"儲存過程發生錯誤: {e}")
            # 嘗試備用方案：直接寫入檔案
            try:
                file_path = r"C:\temp\testNote.md"
                os.makedirs(os.path.dirname(file_path), exist_ok=True)

                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(markdown_content)

                print(f"檔案已直接寫入到: {file_path}")
            except Exception as e2:
                print(f"備用儲存方案也失敗: {e2}")
                return False
        # 在儲存對話框中輸入檔案路徑
        save_dialog = app.window(title_re=r'.*Save As.*')
        if save_dialog.exists():
            # 輸入檔案路徑
            file_path = r"C:\temp\testNote.md"
            
            # 確保目錄存在
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # 在檔案名稱欄位輸入路徑
            filename_edit = save_dialog.child_window(auto_id="1001")  # 通常是檔案名稱編輯框
            filename_edit.type_keys(file_path)
            time.sleep(1)
            
            # 點擊儲存按鈕
            save_button = save_dialog.child_window(title="Save", auto_id="1")
            save_button.click()
            time.sleep(2)
            
            print(f"檔案已儲存到: {file_path}")
        else:
            print("找不到儲存對話框")
            return False
        
        return True
        
    except Exception as e:
        print(f"建立和儲存檔案失敗: {e}")
        return False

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
    # 7. 建立新檔案並寫入 markdown 內容
    print("\n是否要建立新檔案並寫入 markdown 內容？(y/n)")
    user_input = input().strip().lower()
    if user_input == 'y':
        if create_and_save_markdown_file():
            print("新檔案建立和儲存成功！")
        else:
            print("新檔案建立和儲存失敗！")

    # 8. 列出控制項識別符（可選功能）
    print("\n是否要列出 Notepad++ 控制項識別符？(y/n)")
    user_input = input().strip().lower()
    if user_input == 'y':
        print_notepadpp_controls()


if __name__ == "__main__":
    main()