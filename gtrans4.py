import asyncio
from mypkg.module1 import TransLate, LangDetect, CodeLang, LanguageList

async def main():
    print("=== ДЕМОНСТРАЦІЯ МОДУЛЯ 1 (googletrans 4.0.0rc1 - Асинхронно) ===\n")

    text_to_process = "Hello, it is a beautiful day for programming!"
    target_language = "Ukrainian"

    # 2. Визначення мови оригіналу (LangDetect)
    detection_info = await LangDetect(text_to_process, set="all")
    detected_code = await LangDetect(text_to_process, set="lang")
    detected_name = CodeLang(detected_code)

    print(f"Текст для аналізу: '{text_to_process}'")
    print(f"Детекція: {detection_info}")
    print(f"Мова оригіналу: {detected_name} (код: {detected_code})")
    print("-" * 50)

    # 3. Визначення параметрів перекладу
    target_code = CodeLang(target_language)
    print(f"Цільова мова: {target_language}")
    print(f"Код цільової мови: {target_code}")

    # 4. Переклад (TransLate)
    translated_text = await TransLate(text_to_process, scr="auto", dest=target_code)
    print(f"\nРезультат перекладу ({target_code}): {translated_text}")
    print("-" * 50)

    # 5. Демонстрація таблиці мов (LanguageList)
    print("Генерація відформатованої таблиці:")
    await LanguageList(out="screen", text="Добрий день")

if __name__ == "__main__":
    asyncio.run(main())