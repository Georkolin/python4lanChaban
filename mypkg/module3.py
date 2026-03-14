from deep_translator import GoogleTranslator
from langdetect import detect

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        # Автоматичне визначення мови в deep_translator - 'auto'
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        if set == "lang": return lang
        return f"Detected: {lang}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    # Отримуємо словник мов, які точно підтримує цей модуль
    supported = GoogleTranslator().get_supported_languages(as_dict=True)
    lang = lang.lower()
    
    # Якщо передали назву мови (наприклад 'english') -> повертаємо код ('en')
    if lang in supported:
        return supported[lang]
    
    # Якщо передали код (наприклад 'en') -> повертаємо назву ('english')
    for name, code in supported.items():
        if code == lang:
            return name
            
    return "Error"

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        # Отримуємо словник {назва: код} від самого перекладача
        supported_langs = GoogleTranslator().get_supported_languages(as_dict=True)
        
        header = f"{'N':<3} {'Language':<15} {'ISO-639 code':<12}"
        if text:
            header += f" Text"
        
        table_lines = [header, "-" * (len(header) + 20)]
        
        # Збільшуємо до 30 мов, як ти просив
        count = 1
        for name, code in list(supported_langs.items())[:30]:
            row = f"{count:<3} {name.capitalize():<15} {code:<12}"
            if text:
                try:
                    # Перекладаємо текст саме на ту мову, код якої ми отримали
                    translated = GoogleTranslator(source='auto', target=code).translate(text)
                    row += f" {translated}"
                except:
                    row += " [Error]"
            table_lines.append(row)
            count += 1
            
        final_table = "\n".join(table_lines) + "\n........................\nOk"
        
        if out == "screen":
            print(final_table)
        else:
            with open("lang_list_mod3.txt", "w", encoding="utf-8") as f:
                f.write(final_table)
        
        return "Ok"
    except Exception as e:
        print(f"Error generating table: {e}")
        return "Error"