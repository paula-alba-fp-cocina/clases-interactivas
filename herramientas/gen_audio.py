import json, os, re, subprocess, sys, wave

# Uso: python gen_audio.py GUION.md CARPETA_AUDIO [VELOCIDAD]
# VELOCIDAD = length_scale de Piper: 1.0 normal, 1.22 la del proyecto, más alto = más lento.
GUION = sys.argv[1]
OUT = sys.argv[2]
SPEED = float(sys.argv[3]) if len(sys.argv) > 3 else 1.22
HOME = os.path.expanduser("~")
FFMPEG = f"{HOME}/voz-clases/venv/bin/ffmpeg"
MODEL = f"{HOME}/voz-clases/voces/es_AR-daniela-high.onnx"
os.makedirs(OUT, exist_ok=True)

# --- 1. Extraer frases del guion -------------------------------------------
lines = {}
for raw in open(GUION, encoding="utf-8"):
    raw = raw.strip()
    m = re.match(r"^\*\*Pregunta[^*]*?(\d+)\.\*\*\s*(.+)$", raw) or re.match(r"^(\d+)\.\s+(.+)$", raw)
    if not m:
        continue
    n, text = int(m.group(1)), m.group(2)
    text = re.sub(r"\s*\*[\[(].*?[\])]\*\s*$", "", text).strip()
    lines[n] = text
assert sorted(lines) == list(range(1, max(lines) + 1)), "Faltan frases: %s" % sorted(set(range(1, max(lines) + 1)) - set(lines))

TARGET = -18.0
TTS_FIX ={"Maillard": "Maiár"}

def tts_text(t):
    for a, b in TTS_FIX.items():
        t = t.replace(a, b)
    return t

# --- 2. Sintetizar con Piper (modelo cargado una sola vez) ------------------
from piper import PiperVoice, SynthesisConfig
voice = PiperVoice.load(MODEL)
SYN = SynthesisConfig(length_scale=SPEED)

def ff(*args):
    return subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-y", *args],
                          capture_output=True, text=True)

result = {}
for n, text in sorted(lines.items()):
    raw_wav = f"{OUT}/{n:02d}_raw.wav"
    norm_wav = f"{OUT}/{n:02d}_norm.wav"
    mp3 = f"{OUT}/{n:02d}.mp3"
    with wave.open(raw_wav, "wb") as wf:
        voice.synthesize_wav(tts_text(text), wf, syn_config=SYN)
    # Pasada 1: medir sonoridad
    p = ff("-i", raw_wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-")
    js = json.loads(p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1])
    # Pasada 2: normalizar (lineal) + 0,25 s de silencio al final
    gain = TARGET - float(js["input_i"])
    for _ in range(4):
        af = f"volume={gain:.2f}dB,alimiter=limit=0.89:attack=2:release=50:level=false"
        ff("-i", raw_wav, "-af", af, "-ar", "22050", "-ac", "1", norm_wav + ".tmp.wav")
        p = ff("-i", norm_wav + ".tmp.wav", "-af", "loudnorm=print_format=json", "-f", "null", "-")
        got = float(json.loads(p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1])["input_i"])
        if abs(got - TARGET) <= 0.3:
            break
        gain += TARGET - got
    ff("-i", norm_wav + ".tmp.wav", "-af", "apad=pad_dur=0.25", norm_wav)
    with wave.open(norm_wav) as w:
        dur = w.getnframes() / w.getframerate()
    ff("-i", norm_wav, "-codec:a", "libmp3lame", "-b:a", "64k", mp3)
    # Verificación: sonoridad final del MP3
    p = ff("-i", mp3, "-af", "loudnorm=print_format=json", "-f", "null", "-")
    out_i = json.loads(p.stderr[p.stderr.rindex("{"):p.stderr.rindex("}") + 1])["input_i"]
    result[n] = {"text": text, "dur": round(dur, 2), "lufs": float(out_i)}
    print(f"{n:02d} {dur:5.2f}s {out_i:>6} LUFS  {text}")

json.dump(result, open(f"{OUT}/lines.json", "w"), ensure_ascii=False, indent=1)
tot = sum(r["dur"] for r in result.values())
lufs = [r["lufs"] for r in result.values()]
print(f"\nTOTAL narración: {tot:.1f}s · LUFS min {min(lufs)} max {max(lufs)}")
