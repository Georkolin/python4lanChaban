import os, json, asyncio, re
import mypkg.module1 as m1
import mypkg.module2 as m2
import mypkg.module3 as m3

async def main():
    with open("config.json", "r") as f: conf = json.load(f)
    fname = conf['input_file']
    if not os.path.exists(fname): return print("File not found")

    with open(fname, "r", encoding="utf-8") as f: full_text = f.read()
    
    print(f"Файл: {fname}, Розмір: {os.path.getsize(fname)} байт, Символів: {len(full_text)}")
    sentences = [s.strip() for s in re.split(r'[.!?]', full_text) if s.strip()]
    print(f"Речень: {len(sentences)}")

    # Вибір модуля для детекції та перекладу
    mod = conf['module']
    target = conf['target_lang']
    txt_to_tr = ". ".join(sentences[:conf['sentence_count']]) + "."

    if mod == "module1":
        lang = await m1.LangDetect(full_text, "lang")
        tr = await m1.TransLate(txt_to_tr, "auto", target)
    elif mod == "module2":
        lang = m2.LangDetect(full_text, "lang")
        tr = m2.TransLate(txt_to_tr, "auto", target)
    else:
        lang = m3.LangDetect(full_text, "lang")
        tr = m3.TransLate(txt_to_tr, "auto", target)

    print(f"Мова тексту: {lang}")
    if conf['output'] == "screen":
        print(f"\nМова перекладу: {target}\nМодуль: {mod}\nРезультат:\n{tr}")
    else:
        out_name = f"{fname.split('.')[0]}_{target}.txt"
        with open(out_name, "w", encoding="utf-8") as f: f.write(tr)
        print("Ok")

if __name__ == "__main__": asyncio.run(main())