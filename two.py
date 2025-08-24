import os
from pathlib import Path
from PIL import ImageGrab, ImageEnhance
import pytesseract
import keyboard
import re


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class AdvancedTypingAssistant:
    def __init__(self):
        self.previous_text = ""
        self.current_lang = "eng"
        self.last_typed_length = 0
        
    def preprocess_image(self, img):
        enhancer = ImageEnhance.Contrast(img)
        return enhancer.enhance(2.0).convert('L')
    
    def clean_text(self, text):
        # Более тщательная очистка
        text = re.sub(r'[^\w\s\',.!?-]', '', text)  # убираем лишние символы
        return text.strip().lower()
    
    def extract_new_text(self, current_text):
        """Умное извлечение нового текста"""
        if not self.previous_text:
            return current_text
        
        # Ищем общее начало
        common_prefix = os.path.commonprefix([self.previous_text, current_text])
        
        # Новый текст - это все что после общего префикса
        new_text = current_text[len(common_prefix):].strip()
        
        return new_text
    121
    def smart_typing(self):
        img = ImageGrab.grab(bbox=(61, 430, 1723, 712))
        img = self.preprocess_image(img)

        file_name = "MyImage.png"

        save_path = Path(__file__).resolve().parent / file_name

        img.save(save_path)
        try:
            current_text = pytesseract.image_to_string(img, lang=self.current_lang, config='--psm 6')
            current_text = self.clean_text(current_text)
            
            if not current_text:
                return
            
            new_text = self.extract_new_text(current_text)
            
            if new_text:
                print(f"📝 Новый текст: '{new_text}'")
                print(f"📋 Полный текст: '{current_text}'")
                
                # Печатаем только новое
                keyboard.write(new_text, delay=0.02)
                
            # Обновляем предыдущий текст
            self.previous_text = current_text
            
        except Exception as e:
            print(f"❌ Ошибка: {e}")
    
    def reset(self):
        self.previous_text = ""
        print("🔄 Кэш сброшен!")

# Использование
assistant = AdvancedTypingAssistant()

keyboard.add_hotkey("1", lambda: setattr(assistant, 'current_lang', "rus"))
keyboard.add_hotkey("2", lambda: setattr(assistant, 'current_lang', "eng")) 
keyboard.add_hotkey("enter", assistant.smart_typing)
keyboard.add_hotkey("r", assistant.reset)

print("🎯 MonkeyType Assistant запущен!")
print("1 - Русский | 2 - Английский | Enter - Печать | R - Сброс")
keyboard.wait()