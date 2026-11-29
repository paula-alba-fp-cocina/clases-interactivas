"""Monta index.html: guion (textos + preguntas) + audios MP3 en base64 dentro del HTML."""
import base64, json, os, re, sys

GUION, TEMPLATE, AUDIO_DIR, OUT = sys.argv[1:5]

lines, questions, last_q = {}, {}, None
for raw in open(GUION, encoding="utf-8"):
    raw = raw.strip()
    m = re.match(r"^\*\*Pregunta[^*]*?(\d+)\.\*\*\s*(.+)$", raw)
    if m:
        last_q = int(m.group(1)); lines[last_q] = m.group(2).strip(); continue
    if last_q and raw.startswith("- ") and ("✅" in raw):
        parts = [p.strip() for p in raw[2:].split(" · ")]
        questions[last_q] = {"opts": [p.replace("✅", "").replace("❌", "").strip() for p in parts],
                             "ok": [i for i, p in enumerate(parts) if "✅" in p][0]}
        last_q = None; continue
    m = re.match(r"^(\d+)\.\s+(.+)$", raw)
    if m:
        lines[int(m.group(1))] = re.sub(r"\s*\*[\[(].*?[\])]\*\s*$", "", m.group(2)).strip()

meta = {}
lj = os.path.join(AUDIO_DIR, "lines.json")
if os.path.exists(lj):
    meta = {int(k): v for k, v in json.load(open(lj, encoding="utf-8")).items()}

LINES, AUDIO, missing = {}, {}, []
for n, text in sorted(lines.items()):
    mp3 = os.path.join(AUDIO_DIR, f"{n:02d}.mp3")
    if n in meta and meta[n]["text"] == text and os.path.exists(mp3):
        LINES[n] = {"text": text, "dur": meta[n]["dur"]}
        AUDIO[n] = "data:audio/mpeg;base64," + base64.b64encode(open(mp3, "rb").read()).decode()
    else:
        LINES[n] = {"text": text, "dur": round(max(1.2, len(text) * 0.058), 2)}
        missing.append(n)

# Duración estimada de un recorrido acertando a la primera:
# todas las escenas + preguntas + "¡Muy bien!" + reto (intro + acierto) + cierre + tarjetas de nivel
seq = [n for n in range(1, 78)] + [82, 83, 84]
hints = {10, 16, 25, 31, 38, 47, 53, 59, 67, 74}
narr = sum(LINES[n]["dur"] for n in seq if n not in hints)
nq = len(questions)
narr += nq * LINES[85]["dur"]
total_s = narr + 2 * 2.6 + nq * 4 + 20   # tarjetas de nivel, ~4 s para pensar cada respuesta, ~20 s en el simulador
data = (f"const LINES = {json.dumps(LINES, ensure_ascii=False)};\n"
        f"const QUESTIONS = {json.dumps(questions, ensure_ascii=False)};\n"
        f"const AUDIO = {json.dumps(AUDIO)};\n"
        f"const CLASS_MIN = {round(total_s / 60)};\n")
html = open(TEMPLATE, encoding="utf-8").read().replace("/*DATA*/", data)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(html)
print(f"frases={len(LINES)} preguntas={nq} audios={len(AUDIO)} sin_audio={len(missing)} "
      f"narración_recorrido={narr:.0f}s total_estimado={total_s:.0f}s (~{total_s/60:.1f} min) tamaño={len(html)/1e6:.2f} MB")
if missing and AUDIO:
    print("Sin audio:", missing)
