from mypkg.module2 import TransLate, LangDetect, CodeLang, LanguageList
import sys

def main():
    print(f"Контейнер Python {sys.version.split()[0]}")
    
    text_to_test = "Hello, world!"
    
    # 1. Визначення мови (LangDetect)
    detection = LangDetect(text_to_test, set="all")
    print(f"Текст: '{text_to_test}'")
    print(f"Визначення: {detection}")
    
    # 2. Робота з кодами (CodeLang)
    lang_code = LangDetect(text_to_test, set="lang")
    lang_name = CodeLang(lang_code)
    print(f"Код мови: {lang_code} -> Назва мови: {lang_name}")
    
    # 3. Переклад (TransLate)
    target = "uk"
    translated = TransLate(text_to_test, "auto", target)
    print(f"Переклад на '{CodeLang(target)}': {translated}")
    
    print("-" * 50)
    
    # 4. Вивід таблиці (LanguageList)
    print("Генерація таблиці (Module 2):")
    LanguageList("screen", "Привіт")

if __name__ == "__main__":
    main()