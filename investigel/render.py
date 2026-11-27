#!/usr/bin/env python3
"""Investigel-Renderer: script.json + Igel-Posen -> fertiges TikTok-Video (1080x1920, 30 fps).

    python3 render.py videos/001-bankberater/script.json [--out video.mp4] [--preview]

Format von script.json: siehe README.md. Posen liegen in ./poses/<name>.png,
optional ./assets/logo.png. Eine Voiceover-Datei (script.json: "voice") wird
auf die Beats verteilt; ohne Voiceover wird die Sprechzeit geschätzt.
"""
import argparse, json, math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, SR = 1080, 1920, 30, 44100
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
COL = {"bg": (11, 15, 20), "green": (25, 230, 140), "red": (255, 59, 48), "yellow": (255, 214, 10),
       "white": (255, 255, 255), "gray": (150, 158, 170), "blue": (80, 160, 255)}
MARK = {"*": "yellow", "!": "red", "+": "green"}  # *gelb*  !rot!  +grün+
_fonts = {}


def font(size, bold=False):
    k = (size, bold)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(FONT_B if bold else FONT, size)
    return _fonts[k]


# ---------- Easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_back(x, s=1.9):
    x = clamp(x) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


# ---------- Text ----------
def parse_marked(text):
    """'Das ist *gelb* und !auch rot!' -> [(wort, farbe), ...]  (Markierung darf mehrere Wörter umfassen)"""
    text = "".join(ch for ch in text if ord(ch) < 0x2190 or ch in "€…–—")  # keine Emojis (Font kann sie nicht)
    out, state = [], None
    for w in text.split():
        if state is None and len(w) > 1 and w[0] in MARK:
            state = w[0]; w = w[1:]
        c = MARK[state] if state else "white"
        if state and w.endswith(state) or (state and state in w):
            i = w.find(state); w = w[:i] + w[i + 1:]; state = None
        if w: out.append((w, c))
    return out


def wrap(words, f, maxw):
    lines, cur = [], []
    for w in words:
        test = " ".join(x[0] for x in cur + [w])
        if cur and f.getlength(test) > maxw:
            lines.append(cur); cur = [w]
        else:
            cur.append(w)
    if cur: lines.append(cur)
    return lines


def text_block(words, maxw, size, min_size=54, max_lines=3, stroke=10, line_gap=1.05):
    """Rendert farbig markierte Wörter als zentrierten Block (RGBA)."""
    while True:
        f = font(size)
        lines = wrap(words, f, maxw)
        if len(lines) <= max_lines or size <= min_size: break
        size -= 6
    lh = int(size * line_gap)
    img = Image.new("RGBA", (maxw + 2 * stroke + 40, lh * len(lines) + 2 * stroke + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    sp = f.getlength(" ")
    for i, line in enumerate(lines):
        lw = sum(f.getlength(w) for w, _ in line) + sp * (len(line) - 1)
        x = (img.width - lw) / 2; y = stroke + 10 + i * lh
        for w, c in line:
            d.text((x, y), w, font=f, fill=COL[c], stroke_width=stroke, stroke_fill=(0, 0, 0))
            x += f.getlength(w) + sp
    return img


def paste_center(base, im, cx, cy, scale=1.0, rot=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01: return
    if abs(scale - 1) > 0.005:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = im.getchannel("A").point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def fmt_num(v, decimals=0):
    s = f"{v:,.{decimals}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


# ---------- Hintergrund ----------
def make_bg(tint):
    img = Image.new("RGB", (W, H), COL["bg"])
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([W / 2 - 650, 300, W / 2 + 650, 1500], fill=tuple(int(c * 0.28) for c in tint))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.fromarray(np.clip(np.asarray(img, np.int16) + np.asarray(glow, np.int16), 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for x in range(0, W, 90): d.line([x, 0, x, H], fill=(22, 28, 36), width=2)
    for y in range(0, H, 90): d.line([0, y, W, y], fill=(22, 28, 36), width=2)
    return img.convert("RGBA")


POSE_TINT = {"wuetend": "red", "schock": "red", "geld": "green", "cool": "blue", "lachen": "green"}


# ---------- Audio ----------
def sfx_bank():
    t = lambda d: np.linspace(0, d, int(SR * d), False)
    rng = np.random.default_rng(1)
    b = {}
    x = t(0.35); n = rng.standard_normal(len(x))
    k = np.exp(-((x - 0.17) / 0.09) ** 2)
    n = np.convolve(n, np.ones(12) / 12, "same")
    b["whoosh"] = 0.35 * n * k
    x = t(0.9)
    b["boom"] = 0.9 * np.sin(2 * np.pi * (55 + 90 * np.exp(-x * 18)) * x) * np.exp(-x * 4.5) \
        + 0.25 * rng.standard_normal(len(x)) * np.exp(-x * 30)
    x = t(0.7)
    b["ding"] = 0.35 * (np.sin(2 * np.pi * 1568 * x) + 0.6 * np.sin(2 * np.pi * 2093 * x)) * np.exp(-x * 6)
    x = t(0.08)
    b["pop"] = 0.3 * np.sin(2 * np.pi * (900 - 5000 * x) * x) * np.exp(-x * 40)
    x = t(0.5)
    b["fail"] = 0.3 * np.sign(np.sin(2 * np.pi * (300 - 360 * x) * x)) * np.exp(-x * 3)
    x = t(0.25)
    b["tick"] = 0.15 * np.sin(2 * np.pi * 2400 * x) * np.exp(-x * 60)
    return b


def music_bed(dur, bpm=104):
    n = int(SR * dur); out = np.zeros(n); beat = 60 / bpm
    rng = np.random.default_rng(2)
    kt = np.linspace(0, 0.3, int(SR * 0.3), False)
    kick = np.sin(2 * np.pi * (45 + 120 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 9)
    hat = rng.standard_normal(int(SR * 0.05)) * np.exp(-np.linspace(0, 0.05, int(SR * 0.05)) * 90)
    bass_notes = [55, 55, 65.4, 49]
    i = 0
    while i * beat < dur:
        s = int(i * beat * SR)
        def add(sig, pos, g):
            e = min(n, pos + len(sig)); out[pos:e] += g * sig[:e - pos]
        add(kick, s, 0.5)
        add(hat, s + int(beat / 2 * SR), 0.12)
        bt = np.linspace(0, beat, int(SR * beat), False)
        f0 = bass_notes[(i // 4) % 4]
        add(np.sin(2 * np.pi * f0 * bt) * np.exp(-bt * 3), s, 0.25)
        i += 1
    return out


def read_wav(path):
    with wave.open(path) as w:
        ch, sw, sr = w.getnchannels(), w.getsampwidth(), w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), {2: np.int16, 4: np.int32}[sw]).astype(np.float32)
    data = data.reshape(-1, ch).mean(1) / (2 ** (8 * sw - 1))
    if sr != SR:
        data = np.interp(np.arange(0, len(data) * SR / sr) * sr / SR, np.arange(len(data)), data)
    return data


# ---------- Timing ----------
def plan(script, voice_len):
    wps = script.get("wps", 3.1)
    beats = script["beats"]
    for b in beats:
        b["_words"] = parse_marked(b.get("say", ""))
        est = len(b["_words"]) / wps + 0.25
        b["_dur"] = b.get("dur", max(1.3, est))
    total = sum(b["_dur"] for b in beats)
    if voice_len:  # Beats auf Voiceover-Länge strecken
        k = voice_len / total
        for b in beats: b["_dur"] *= k
    t = 0.0
    for b in beats:
        b["_t0"] = t; b["_t1"] = t + b["_dur"]; t = b["_t1"]
        words = b["_words"]
        talk = b["_dur"] - 0.2
        weights = [len(w) + 3 for w, _ in words] or [1]
        acc, tot = 0.0, sum(weights)
        b["_wt"] = []
        for wgt in weights:
            b["_wt"].append(b["_t0"] + 0.08 + talk * acc / tot); acc += wgt
        # Caption-Häppchen: max 4 Wörter / 22 Zeichen
        chunks, cur = [], []
        for i, (w, _) in enumerate(words):
            if cur and (len(cur) >= 4 or len(" ".join(words[j][0] for j in cur + [i])) > 22):
                chunks.append(cur); cur = []
            cur.append(i)
            if w.endswith((".", "?", "!", ":")): chunks.append(cur); cur = []
        if cur: chunks.append(cur)
        b["_chunks"] = chunks
    return t


# ---------- Visuals ----------
def draw_visual(base, b, lt, d):
    v = b.get("visual"); dur = b["_dur"]
    if not v: return
    typ = v["type"]
    if typ == "number":
        p = ease_out(lt / v.get("speed", 0.9))
        val = v.get("from", 0) + (v["to"] - v.get("from", 0)) * p
        txt = v.get("prefix", "") + fmt_num(val, v.get("decimals", 0)) + v.get("suffix", "")
        sc = 1 + 0.15 * math.exp(-max(0, lt - v.get("speed", 0.9)) * 8) * (p >= 1)
        im = text_block([(txt, v.get("color", "yellow"))], 1000, 170, min_size=90, max_lines=1, stroke=12)
        paste_center(base, im, W / 2 - 30, 760, scale=sc * ease_back(lt / 0.25))
        if v.get("label"):
            lab = text_block(parse_marked(v["label"]), 900, 60, max_lines=2, stroke=8)
            paste_center(base, lab, W / 2 - 30, 920, alpha=clamp(lt / 0.3))
    elif typ == "card":
        lines = v["lines"]
        card = Image.new("RGBA", (860, 140 + 125 * len(lines)), (0, 0, 0, 0))
        cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([0, 0, card.width - 1, card.height - 1], 40, fill=(20, 26, 34, 235), outline=(60, 70, 85), width=4)
        step = min(0.45, (dur - 0.4) / max(1, len(lines)))
        for i, ln in enumerate(lines):
            lt_i = lt - i * step
            if lt_i < 0: continue
            im = text_block(parse_marked(ln), 780, 84, max_lines=1, stroke=0)
            paste_center(card, im, card.width / 2, 110 + i * 125, scale=ease_back(lt_i / 0.25))
        paste_center(base, card, W / 2 - 30, 790, scale=ease_back(lt / 0.3))
    elif typ == "compare":
        items = v["items"]; vmax = max(i["value"] for i in items)
        n = len(items); bw = 250; gap = 80; x0 = W / 2 + 50 - (n * bw + (n - 1) * gap) / 2
        floor, hmax = 1060, 470
        for k, it in enumerate(items):
            p = ease_out((lt - k * 0.5) / 0.9)
            if lt - k * 0.5 < 0: continue
            h = hmax * it["value"] / vmax * p
            x = x0 + k * (bw + gap); c = COL[it.get("color", "green")]
            d.rounded_rectangle([x, floor - h, x + bw, floor], 26, fill=c + (255,))
            val = text_block([(fmt_num(it["value"] * p) + v.get("suffix", " €"), it.get("color", "green"))], 420, 66, max_lines=1, stroke=8)
            paste_center(base, val, x + bw / 2, floor - h - 55)
            lab = text_block(parse_marked(it["label"]), 380, 48, max_lines=2, stroke=6)
            paste_center(base, lab, x + bw / 2, floor + 60)
    elif typ == "growth":
        yrs, start = v["years"], v.get("start", 1)
        series = [[start * (1 + r) ** y for y in range(yrs + 1)] for r in v["rates"]]
        vmax = max(s[-1] for s in series)
        x0, x1, y0, y1 = 120, 920, 1080, 560
        d.line([x0, y0, x1, y0], fill=(90, 100, 115), width=4); d.line([x0, y0, x0, y1 - 20], fill=(90, 100, 115), width=4)
        p = ease_out(lt / max(0.8, dur * 0.7)); upto = p * yrs
        for s, c, lab in zip(series, v["colors"], v["labels"]):
            pts = [(x0 + (x1 - x0) * y / yrs, y0 - (y0 - y1) * s[y] / vmax) for y in range(int(upto) + 1)]
            fr = upto - int(upto)
            if int(upto) < yrs:
                a, bb = s[int(upto)], s[int(upto) + 1]
                pts.append((x0 + (x1 - x0) * upto / yrs, y0 - (y0 - y1) * (a + (bb - a) * fr) / vmax))
            if len(pts) > 1: d.line(pts, fill=COL[c] + (255,), width=14, joint="curve")
            ex, ey = pts[-1]
            d.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=COL[c] + (255,))
            cur = start * (1 + v["rates"][v["colors"].index(c)]) ** upto
            tag = text_block([(lab + ": " + fmt_num(cur) + " €", c)], 600, 44, max_lines=1, stroke=6)
            paste_center(base, tag, min(ex, x1 - 150), ey - 50)
        yl = text_block([(f"{int(upto)} Jahre", "gray")], 400, 44, max_lines=1, stroke=6)
        paste_center(base, yl, x1 - 60, y0 + 50)


# ---------- Hauptrender ----------
def render(script_path, out=None, preview=False):
    sdir = os.path.dirname(os.path.abspath(script_path))
    script = json.load(open(script_path))
    voice = None
    if script.get("voice") and os.path.exists(os.path.join(sdir, script["voice"])):
        voice = read_wav(os.path.join(sdir, script["voice"]))
    total = plan(script, len(voice) / SR if voice is not None else None)
    beats = script["beats"]
    out = out or os.path.join(sdir, "video.mp4")

    poses_dir = os.path.join(ROOT, "poses")
    poses = {}
    for b in beats:
        n = b.get("pose", "neutral")
        if n not in poses:
            im = Image.open(os.path.join(poses_dir, n + ".png")).convert("RGBA")
            k = 760 / max(im.size); poses[n] = im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    bgs = {}
    logo = None
    lp = os.path.join(ROOT, "assets", "logo.png")
    if os.path.exists(lp):
        logo = Image.open(lp).convert("RGBA"); k = 110 / logo.height
        logo = logo.resize((int(logo.width * k), 110), Image.LANCZOS)
    handle = text_block([(script.get("handle", "@investigel"), "white")], 500, 34, max_lines=1, stroke=4)
    disc = text_block([(w, "gray") for w in script.get("disclaimer", "Keine Anlageberatung. Nur Unterhaltung & Bildung.").split()],
                      900, 26, max_lines=2, stroke=3)
    hook_cache, cap_cache = {}, {}
    rnd = random.Random(7)

    # ---- Audio-Mix ----
    bank = sfx_bank(); n = int(total * SR) + SR
    mix = np.zeros(n)
    def add(name, t, g=1.0):
        s = bank[name]; p = int(t * SR); e = min(n, p + len(s)); mix[p:e] += g * s[:e - p]
    prev = None
    for b in beats:
        if b.get("pose") != prev: add("whoosh", b["_t0"])
        prev = b.get("pose")
        if b.get("text"): add("pop", b["_t0"] + 0.02, 0.7)
        for s in ([b["sfx"]] if isinstance(b.get("sfx"), str) else b.get("sfx", [])):
            add(s, b["_t0"] + 0.05)
        v = b.get("visual") or {}
        if v.get("type") == "number": add("ding", b["_t0"] + v.get("speed", 0.9))
        if v.get("type") == "card":
            step = min(0.45, (b["_dur"] - 0.4) / max(1, len(v["lines"])))
            for i in range(len(v["lines"])): add("tick", b["_t0"] + i * step)
    if script.get("music", True): mix += 0.35 * music_bed(n / SR)
    if voice is not None: mix[:len(voice)] += 1.0 * voice[:n]
    mix = mix / max(1.0, np.abs(mix).max() / 0.95)
    apath = out + ".wav"
    with wave.open(apath, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    # ---- Video ----
    nframes = int(total * FPS)
    frames = range(nframes) if not preview else [int(b["_t0"] * FPS + min(b["_dur"] * 0.6, 1.0) * FPS) for b in beats]
    ff = None
    if not preview:
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                               "-r", str(FPS), "-i", "-", "-i", apath, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                              stdin=subprocess.PIPE)
    shots = []
    for fi in frames:
        t = fi / FPS
        bi = next((i for i, b in enumerate(beats) if b["_t0"] <= t < b["_t1"]), len(beats) - 1)
        b = beats[bi]; lt = t - b["_t0"]
        pose = b.get("pose", "neutral"); tint = POSE_TINT.get(pose, "gray")
        if tint not in bgs: bgs[tint] = make_bg(COL[tint])
        frame = bgs[tint].copy()
        d = ImageDraw.Draw(frame)
        fx = b.get("fx", [])
        v = b.get("visual"); big_visual = v and v["type"] in ("number", "card", "compare", "growth")

        # Igel
        new_pose = bi == 0 or beats[bi - 1].get("pose") != pose
        ent = ease_back(lt / 0.28) if new_pose else 1.0
        hop = 0.0
        for wt in b["_wt"]:
            if wt <= t: hop = max(hop, math.exp(-(t - wt) * 14))
        bob = math.sin(t * 2 * math.pi * 1.1) * 8
        sx = 1 + 0.04 * hop; sy = 1 - 0.05 * hop
        shake = (rnd.uniform(-1, 1) * 16 * math.exp(-lt * 1.5), rnd.uniform(-1, 1) * 10 * math.exp(-lt * 1.5)) if "shake" in fx else (0, 0)
        if big_visual:
            hx, hy, hs = 150, 1150, 0.36
        else:
            hx, hy, hs = W / 2 - 30, 900, 1.0
        im = poses[pose]
        iw, ih = int(im.width * hs * sx * ent), int(im.height * hs * sy * ent)
        if iw > 2 and ih > 2:
            pim = im.resize((iw, ih), Image.BILINEAR)
            rot = (math.sin(t * 9) * 3 if "shake" in fx else math.sin(t * 2.3) * 2) + (-8 if "tilt" in fx else 0)
            if rot: pim = pim.rotate(rot, resample=Image.BILINEAR, expand=True)
            frame.alpha_composite(pim, (int(hx - pim.width / 2 + shake[0]), int(hy + ih * 0.5 - pim.height - hop * 22 + bob + shake[1] - ih * 0.0)))

        draw_visual(frame, b, lt, d)

        # Stempel
        if v and v["type"] == "stamp" and lt > v.get("at", 0.25):
            st = lt - v.get("at", 0.25)
            key = ("stamp", v["text"])
            if key not in hook_cache:
                tb = text_block([(w_, v.get("color", "red")) for w_ in v["text"].split()], 900, v.get("size", 150), max_lines=2, stroke=0)
                box = Image.new("RGBA", (tb.width + 60, tb.height + 40), (0, 0, 0, 0))
                bd = ImageDraw.Draw(box); c = COL[v.get("color", "red")]
                bd.rounded_rectangle([4, 4, box.width - 5, box.height - 5], 24, outline=c, width=14)
                box.alpha_composite(tb, (30, 20))
                r = math.radians(abs(v.get('rot', 12))); bw_ = box.width * math.cos(r) + box.height * math.sin(r)
                if bw_ > 880: k = 880 / bw_; box = box.resize((int(box.width * k), int(box.height * k)), Image.LANCZOS)
                hook_cache[key] = box
            paste_center(frame, hook_cache[key], W / 2 - 30, v.get("y", 1000), scale=1 + 1.6 * (1 - ease_out(st / 0.18)), rot=v.get("rot", 12), alpha=clamp(st / 0.08))

        # Hook-/Headline-Text oben
        if b.get("text"):
            key = b["text"]
            if key not in hook_cache:
                hook_cache[key] = text_block(parse_marked(b["text"].upper()), 900, 96, min_size=60, max_lines=3, stroke=12)
            tb = hook_cache[key]
            sc = ease_back(lt / 0.22) if (bi == 0 or beats[bi - 1].get("text") != b["text"]) else 1
            if "punch" in fx: sc *= 1 + 0.12 * math.exp(-lt * 6)
            paste_center(frame, tb, W / 2 - 30, 330 + tb.height / 2 - 60, scale=sc)

        # Captions Wort für Wort
        words = b["_words"]
        if words:
            wi = max([i for i, wt in enumerate(b["_wt"]) if wt <= t] or [0])
            ch = next(c for c in b["_chunks"] if wi in c)
            key = (bi, tuple(ch), wi)
            if key not in cap_cache:
                cw = [(words[i][0], "yellow" if i == wi else "white") for i in ch]
                cap_cache[key] = text_block(cw, 860, 74, min_size=56, max_lines=2, stroke=10)
            pop = 1 + 0.08 * math.exp(-(t - b["_wt"][wi]) * 18)
            cap_y = 1330 if not big_visual else 1360
            paste_center(frame, cap_cache[key], W / 2 - 30, cap_y, scale=pop)

        # Branding + Disclaimer
        if logo: frame.alpha_composite(logo, (60, 170))
        else: frame.alpha_composite(handle, (40, 175))
        frame.alpha_composite(disc, (int(W / 2 - 30 - disc.width / 2), 1450))

        rgb = frame.convert("RGB")
        if "punch" in fx:  # Kamera-Zoom-Punch
            z = 1 + 0.08 * math.exp(-lt * 7)
            if z > 1.002:
                cw_, ch_ = int(W / z), int(H / z)
                rgb = rgb.crop(((W - cw_) // 2, (H - ch_) // 2, (W + cw_) // 2, (H + ch_) // 2)).resize((W, H), Image.BILINEAR)
        if preview: shots.append(rgb)
        else: ff.stdin.write(rgb.tobytes())
        if not preview and fi % 60 == 0:
            print(f"\r  Frame {fi}/{nframes}", end="", flush=True)

    if preview:
        cols = 4; rows = math.ceil(len(shots) / cols); tw, th = 270, 480
        sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
        for i, s in enumerate(shots): sheet.paste(s.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
        p = os.path.join(sdir, "preview.jpg"); sheet.save(p, quality=85); print("Preview:", p)
    else:
        ff.stdin.close(); ff.wait()
        print(f"\nFertig: {out}  ({total:.1f} s)")
    os.remove(apath)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("--out"); ap.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    render(a.script, a.out, a.preview)
