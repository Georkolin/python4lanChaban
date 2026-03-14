import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        res = await translator.translate(text, src=scr, dest=dest)
        return res.text
    except Exception as e: return f"Error: {e}"

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        det = await translator.detect(text)
        if set == "lang": return det.lang
        if set == "confidence": return str(det.confidence)
        return f"Language: {det.lang}, Confidence: {det.confidence}"
    except Exception as e: return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES: return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang: return code
    return "Error: Not found"

async def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        header = f"{'N':<3} {'Language':<15} {'ISO-639 code':<12}"
        if text: header += " Text"
        table = [header, "-" * len(header)]
        
        for i, (code, name) in enumerate(list(LANGUAGES.items())[:10], 1):
            row = f"{i:<3} {name.capitalize():<15} {code:<12}"
            if text:
                res = await translator.translate(text, dest=code)
                row += f" {res.text}"
            table.append(row)
        
        res_str = "\n".join(table) + "\n........................\nOk"
        if out == "screen": print(res_str)
        else:
            with open("lang_list_mod1.txt", "w", encoding="utf-8") as f: f.write(res_str)
        return "Ok"
    except Exception as e: return f"Error: {e}"