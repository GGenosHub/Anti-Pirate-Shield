import tkinter as tk
import random
import subprocess
import hashlib
import sys
import winsound

# Твой персональный ключ доступа
Allowed_HWID = "7bd0e07e0fe47b1ae29a7f6d1e1a1319af105cfdbf7aab2031015fb8210febe0"

def get_current_hwid():
    try:
        # Получаем UUID через системную команду Windows
        raw_id = subprocess.check_output('wmic csproduct get uuid', shell=True).decode().strip()
        actual_id = raw_id.split('\n')[-1].strip()
        return hashlib.sha256(actual_id.encode()).hexdigest()
    except:
        return "ERROR_GETTING_ID"

def fly_away():
    """Эффект безумного окна при попытке взлома или чужом HWID"""
    screen_width = app.winfo_screenwidth()
    screen_height = app.winfo_screenheight()
    new_x = random.randint(0, screen_width - 450)
    new_y = random.randint(0, screen_height - 300)
    
    app.geometry(f"450x300+{new_x}+{new_y}")
    
    # Системный писк для паники
    winsound.Beep(1000, 150)
    
    app.after(200, fly_away)

def check_license():
    current_id = get_current_hwid()
    if current_id == Allowed_HWID:
        canvas.itemconfig(status_text, text="✅ ACCESS GRANTED", fill="#00ff41")
        # Через 2 секунды закрываем заставку и запускаем основной код
        app.after(2000, lambda: [app.destroy(), start_main_app()])
    else:
        canvas.itemconfig(status_text, text="❌ PIRACY DETECTED", fill="#ff0000")
        fly_away()

def start_main_app():
    # Сюда вставляй запуск своего основного софта (например, NetWatcher)
    print("Основной модуль запущен.")

# --- Настройка GUI ---
app = tk.Tk()
app.overrideredirect(True) # Убираем стандартные кнопки закрытия
app.geometry("450x300+500+300")
app.wm_attributes("-transparentcolor", "#123456") # Цвет прозрачности

canvas = tk.Canvas(app, width=450, height=300, bg="#123456", highlightthickness=0)
canvas.pack()

# Рисование скругленной формы
def round_rect(x1, y1, x2, y2, radius, **kwargs):
    points = [x1+radius, y1, x1+radius, y1, x2-radius, y1, x2-radius, y1, x2, y1, x2, y1+radius, x2, y1+radius, x2, y2-radius, x2, y2-radius, x2, y2, x2-radius, y2, x2-radius, y2, x1+radius, y2, x1+radius, y2, x1, y2, x1, y2-radius, x1, y2-radius, x1, y1+radius, x1, y1+radius, x1, y1]
    return canvas.create_polygon(points, **kwargs, smooth=True)

# Отрисовка интерфейса
round_rect(5, 5, 445, 295, radius=50, fill="#1a0000", outline="#ff0000", width=2)
canvas.create_text(225, 80, text="USERG LABS", fill="#ff0000", font=("Consolas", 20, "bold"))
canvas.create_text(225, 120, text="ANTI-PIRACY SHIELD", fill="#880000", font=("Consolas", 10))
status_text = canvas.create_text(225, 190, text="SCANNING HWID...", fill="#ffffff", font=("Consolas", 14))
canvas.create_text(225, 260, text="PROTECTED BY USERG_LABS", fill="#444", font=("Consolas", 8))

app.after(1500, check_license)
app.mainloop()
