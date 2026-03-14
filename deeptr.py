from mypkg.module3 import TransLate, LangDetect, CodeLang, LanguageList

def main():
    print("ДЕМОНСТРАЦІЯ МОДУЛЯ 3 (deep_translator + langdetect)")
    
    # 1. Тест перекладу
    text_to_tr = "Добрий день"
    translated = TransLate(text_to_tr, scr="uk", dest="en")
    print(f"\nПереклад '{text_to_tr}' на англійську: {translated}")
    
    # 2. Тест визначення мови
    sample_text = "Cześć, jak się masz?"
    detected = LangDetect(sample_text, set="all")
    print(f"\nВизначення мови для '{sample_text}': {detected}")
    
    # 3. Тест кодів мов
    print(f"\nКод для 'German': {CodeLang('German')}")
    print(f"Назва для 'uk': {CodeLang('uk')}")
    
    # 4. Вивід таблиці 
    print("\nГенерація таблиці всіх мов:")
    LanguageList(out="screen", text="Добрий день")

if __name__ == "__main__":
    main()