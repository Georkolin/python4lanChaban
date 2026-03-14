import sys
import googletrans as gt

if sys.version_info >= (3, 13):
    print("WARNING: Module 2 is for Python < 3.13 and googletrans 3.1.0a0")

translator = gt.Translator()

def TransLate(text, scr, dest):
    try: return translator.translate(text, src=scr, dest=dest).text
    except Exception as e: return f"Error: {e}"

def LangDetect(text, set="all"):
    try:
        det = translator.detect(text)
        if set == "lang": return det.lang
        if set == "confidence": return str(det.confidence)
        return f"{det.lang}, {det.confidence}"
    except Exception as e: return f"Error: {e}"

def CodeLang(lang):
    lang = lang.lower()
    if lang in gt.LANGUAGES: return gt.LANGUAGES[lang]
    for code, name in gt.LANGUAGES.items():
        if name.lower() == lang: return code
    return "Error"

def LanguageList(out="screen", text=None):
    header = f"{'N':<3} {'Language':<15} {'ISO-639 code':<12}"
    if text: header += " Text"
    table = [header, "-" * len(header)]
    for i, (code, name) in enumerate(list(gt.LANGUAGES.items())[:10], 1):
        row = f"{i:<3} {name.capitalize():<15} {code:<12}"
        if text: row += f" {translator.translate(text, dest=code).text}"
        table.append(row)
    res = "\n".join(table) + "\nOk"
    if out == "screen": print(res)
    else:
        with open("lang_list_mod2.txt", "w", encoding="utf-8") as f: f.write(res)
    return "Ok"