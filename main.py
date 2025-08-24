import os
from PIL import ImageGrab, ImageEnhance
from pathlib import Path
import pyautogui
import pytesseract
# import pyautogui
import keyboard

import time

# print("Наведите курсор на верхний левый угол текста и нажмите Ctrl+C")

# # Получаем первую координату
# keyboard.wait("ctrl+c")
# pos1 = pyautogui.position()
# print(f"Первая точка: {pos1}")

# print("Наведите курсор на нижний правый угол текста и нажмите Ctrl+C")
# keyboard.wait("ctrl+c")
# # Получаем вторую координату
# pos2 = pyautogui.position()
# print(f"Вторая точка: {pos2}")

# # Формируем область
# area = (pos1.x, pos1.y, pos2.x, pos2.y)
# print(f"Область для скриншота: {area}")
current_lang = "eng"

def preprocess_image(img):
    # Увеличиваем контраст
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(2.0)
    
    # Увеличиваем резкость
    enhancer = ImageEnhance.Sharpness(img)
    img = enhancer.enhance(2.0)
    
    # Конвертируем в черно-белое
    img = img.convert('L')
    
    return img

def switch_to_russia():
    global current_lang
    current_lang = "rus"
    print("русский")

def switch_to_english():
    global current_lang
    current_lang = "eng"
    print("англ")


keyboard.add_hotkey("1", switch_to_russia)
keyboard.add_hotkey("2", switch_to_english)


past_text = []
keyboard.add_hotkey("3", lambda: past_text.clear())
while True:
    keyboard.wait("enter")
    img = ImageGrab.grab(bbox=(61, 430, 1723, 712))
    img = preprocess_image(img)
    pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract'

    file_name = "MyImage.png"

    save_path = Path(__file__).resolve().parent / file_name

    img.save(save_path)

    text: str = pytesseract.image_to_string(img, lang=current_lang, config='--psm 6')

        # Print the extracted text
    text = (text.strip()
                .replace('\n', ' ')
                .replace('|', 'I')
                .replace('`', "'")
                .replace("]", '')
                .replace("[", ''))
        
    past_text.append(text)
    if len(past_text) > 1:
        if text.startswith(past_text[0]):
            text = text.removeprefix(past_text[0])
    print("\n\n"+text)
    if len(past_text) >= 10:
        past_text = []
    keyboard.write(text, delay=0.035)
    continue



















