#!/usr/bin/env python3
"""Promo videos v2: kinetic captions, punch-in footage, music bed from the trailer pipeline. Usage: build2.py long|short"""
import re, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

S = Path(__file__).parent
REC = Path("/Volumes/T7/Aufnahmen/probelauf-8021x")
OUT = Path("/Volumes/T7/Projekte/facharbeit/probelauf-8021x/werbung")
PDF = Path("/Volumes/T7/Projekte/facharbeit/probelauf-8021x/projektdokumentation.pdf")
TRAILER = Path("/Volumes/T7/Projekte/linux-mac/trailer")
FONT = "/System/Library/Fonts/HelveticaNeue.ttc"
BG, FG, MUTED, LIME, BLUE = (11, 13, 17), (255, 255, 255), (165, 172, 186), (215, 255, 62), (96, 150, 255)
NAME, SITE = "Alexander Schneider", "alex-schneider.dev"
FPS = 30


def run(*cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"{cmd[0]} failed: {r.stderr[-700:]}")
    return r


def dur(p):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p).stdout)


def face(style):
    for i in range(16):
        try:
            if ImageFont.truetype(FONT, 20, index=i).getname()[1] == style:
                return i
        except OSError:
            break
    return 1
HEAVY, BOLD, REG = face("Condensed Black"), face("Bold"), face("Regular")


def font(size, idx=None):
    return ImageFont.truetype(FONT, int(size), index=HEAVY if idx is None else idx)


def speech_groups(vo, n):
    """Start/end of n spoken groups, split at the longest pauses."""
    total = dur(vo)
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(vo), "-af", "silencedetect=noise=-34dB:d=0.22", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    sil = [(a, b) for a, b in zip(starts, ends + [total] * len(starts)) if b > a]
    first = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    last = sil[-1][0] if sil and sil[-1][1] > total - 0.05 else total
    inner = sorted((s for s in sil if s[0] > first + 0.05 and s[1] < last - 0.05), key=lambda s: s[0] - s[1])[: n - 1]
    inner.sort()
    if len(inner) < n - 1:                      # fewer pauses than groups: split evenly
        step = (last - first) / n
        return [(first + i * step, first + (i + 1) * step) for i in range(n)]
    edges = [first] + [x for s in inner for x in s] + [last]
    return [(edges[2 * i], edges[2 * i + 1]) for i in range(n)]


def cues(vo, groups, at, big=False):
    out = []
    for (a, b), chunks in zip(speech_groups(S / "vo" / f"{vo}.mp3", len(groups)), groups):
        weight = [len(c.replace("*", "")) + 3 for c in chunks]
        t = a
        for c, w in zip(chunks, weight):
            length = (b - a) * w / sum(weight)
            out.append({"text": c, "start": at + t, "end": at + t + length, "big": big})
            t += length
        out[-1]["end"] += 0.3
    return out


def chunk_image(text, size, max_w):
    """One caption chunk: white heavy type, *marked* words lime, dark outline."""
    f = font(size)
    words, mark = [], False
    for tok in re.split(r"(\*)", text):
        if tok == "*":
            mark = not mark
        else:
            words += [(w, mark) for w in tok.split()]
    probe = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    while max(probe.textlength(w, font=f) for w, _ in words) > max_w * 0.96:    # a single long word must still fit
        size = int(size * 0.94)
        f = font(size)
    space = probe.textlength(" ", font=f)
    lines, cur, width = [], [], 0
    for w, m in words:
        wl = probe.textlength(w, font=f)
        if cur and width + space + wl > max_w:
            lines.append(cur); cur, width = [], 0
        width += (space if cur else 0) + wl
        cur.append((w, m, wl))
    lines.append(cur)
    lh, pad = int(size * 1.08), int(size * 0.22)
    im = Image.new("RGBA", (int(max_w) + 2 * pad, lh * len(lines) + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, line in enumerate(lines):
        total = sum(wl for *_, wl in line) + space * (len(line) - 1)
        x = (im.width - total) / 2
        for w, m, wl in line:
            d.text((x, pad + i * lh), w, font=f, fill=LIME if m else FG, stroke_width=max(6, size // 11), stroke_fill=(0, 0, 0, 255))
            x += wl + space
    return im.crop(im.getbbox())


def bed(name, total, cfg, cuts):
    """Music and effects, synthesized by the trailer's own pipeline."""
    sys.path.insert(0, str(TRAILER))
    import pipeline
    pipeline.BUILD = S
    script = {"cuts": {name: {"duration": total, "audio": cfg, "scenes": [{"at": c, "type": "still"} for c in cuts]}}}
    return pipeline.audio_bed(script, name)


def mix(name, total, starts, cfg, cuts):
    cmd, graph = ["ffmpeg", "-y", "-v", "error", "-i", bed(name, total, cfg, cuts)], []
    for i, (vo, at) in enumerate(starts, start=1):
        cmd += ["-i", S / "vo" / f"{vo}.mp3"]
        graph.append(f"[{i}:a]loudnorm=I=-16:TP=-2,aresample=48000,aformat=channel_layouts=stereo,adelay={int(at * 1000)}:all=1[v{i}]")
    n = len(starts)
    graph.append("".join(f"[v{i}]" for i in range(1, n + 1)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={total},asplit[vo][key]")
    graph.append("[0:a]aresample=48000,volume=1.5[b];[b][key]sidechaincompress=threshold=0.02:ratio=9:attack=15:release=380[duck]")
    graph.append("[duck][vo]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[m]")
    out = S / f"{name}-audio.m4a"
    run(*cmd, "-filter_complex", ";".join(graph), "-map", "[m]", "-t", f"{total:.3f}", "-c:a", "aac", "-b:a", "192k", out)
    return out


def footage(src, a, n, target, size, name, zoom=0.07, pan=None, dark=-0.05):
    w, h = size
    if pan:                                      # vertical: a moving slice of the interface
        x0, x1 = pan
        geo = f"crop=475:844:'{x0}+({x1}-{x0})*t/{target:.3f}':56,scale={w}:{h}:flags=lanczos"
    else:
        geo = (f"crop=1500:844:0:56,scale=w='2*trunc({w // 2}*(1+{zoom}*t/{target:.3f}))':h=-2:eval=frame:flags=bilinear,"
               f"crop={w}:{h}")
    out = S / f"{name}.mp4"
    run("ffmpeg", "-y", "-v", "error", "-ss", a, "-i", REC / src, "-vf",
        f"trim=duration={n},setpts=(PTS-STARTPTS)*{target / n:.6f},fps={FPS},tpad=stop_mode=clone:stop_duration=4,{geo},eq=brightness={dark}:saturation=1.15", "-t", f"{target:.3f}", "-an",
        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", FPS, out)
    return out


def still(image, target, name):
    out = S / f"{name}.mp4"
    run("ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", image, "-t", f"{target:.3f}", "-vf", f"fps={FPS},format=yuv420p",
        "-c:v", "libx264", "-crf", "18", "-r", FPS, out)
    return out


def join(parts, name):
    lst = S / f"{name}.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    out = S / f"{name}-base.mp4"
    run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out)
    return out


def pdf_card(size):
    w, h = size
    run("pdftoppm", "-r", "80", "-png", "-f", "1", "-l", "20", PDF, S / "pg")
    pages = sorted(S.glob("pg-*.png"))
    pick = [pages[0]] + sorted(pages[1:], key=lambda p: p.stat().st_size, reverse=True)[:2]
    im = Image.new("RGB", size, BG)
    ph = int(h * 0.62)
    imgs = [Image.open(p).convert("RGB") for p in pick]
    imgs = [g.resize((int(g.width * ph / g.height), ph)) for g in imgs]
    x = (w - sum(g.width for g in imgs) - 50 * (len(imgs) - 1)) // 2
    for g in imgs:
        im.paste(g, (x, int(h * 0.09)))
        x += g.width + 50
    p = S / f"pdfcard-{w}.png"
    im.save(p)
    return p


def overlay(base, size, total, caps, cuts, badges, end_at, name):
    """Second pass: draw captions, badges, progress bar and end card per frame and lay them over the base video."""
    w, h = size
    tall = h > w
    static = Image.new("RGBA", size, (0, 0, 0, 0))
    grad = Image.new("L", (1, h), 0)
    for y in range(h):
        k = max(0.0, (y - h * 0.5) / (h * 0.5))
        grad.putpixel((0, y), int(170 * k ** 1.6))
    static.paste(Image.new("RGBA", size, (0, 0, 0, 255)), (0, 0), grad.resize(size))
    cache = {}
    def cap_img(c):
        key = (c["text"], c["big"])
        if key not in cache:
            base_size = (150 if tall else 122) if not c["big"] else (190 if tall else 190)
            cache[key] = chunk_image(c["text"], base_size, w * 0.9)
        return cache[key]
    small, mid = font(34 if not tall else 38, BOLD), font(44 if not tall else 50, BOLD)
    out = S / f"{name}-pic.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-i", str(base), "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}",
                             "-r", str(FPS), "-i", "-", "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1[o]", "-map", "[o]",
                             "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)], stdin=subprocess.PIPE)
    for n in range(int(total * FPS)):
        t = n / FPS
        ending = t >= end_at
        im = static.copy() if not ending else Image.new("RGBA", size, (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if not ending:
            d.rectangle((0, 0, int(w * t / end_at), 10), fill=LIME + (255,))
            badge = next((b for a, e, b in badges if a <= t < e), None)
            if badge:
                bw = d.textlength(badge, font=small) + 44
                bx, by = (w - bw) / 2 if tall else 48, 150 if tall else 44
                d.rounded_rectangle((bx, by, bx + bw, by + 62), 31, fill=(0, 0, 0, 200), outline=LIME + (255,), width=3)
                d.text((bx + 22, by + 11), badge, font=small, fill=LIME + (255,))
            tag_w = d.textlength(SITE, font=small)
            d.text(((w - tag_w) / 2 if tall else w - tag_w - 48, h - (150 if tall else 70)), SITE, font=small, fill=(255, 255, 255, 170))
            c = next((c for c in caps if c["start"] <= t < c["end"]), None)
            if c:
                age = t - c["start"]
                img = cap_img(c)
                s = 1 + 0.22 * 2.718 ** (-age * 16)
                img = img.resize((int(img.width * s), int(img.height * s)), Image.BICUBIC)
                if age < 0.07:
                    img.putalpha(img.getchannel("A").point(lambda v: int(v * (0.35 + age / 0.07 * 0.65))))
                cy = h * ((0.44 if tall else 0.5) if c["big"] else (0.70 if tall else 0.78))
                im.alpha_composite(img, (int((w - img.width) / 2), int(cy - img.height / 2)))
        else:
            e = t - end_at
            def rise(text, f, y, fill, delay, box=False):
                a = min(1.0, max(0.0, (e - delay) / 0.3))
                if a <= 0:
                    return
                layer = Image.new("RGBA", size, (0, 0, 0, 0))
                ld = ImageDraw.Draw(layer)
                tw = ld.textlength(text, font=f)
                yy = y + (1 - a) ** 2 * 60
                if box:
                    ld.rounded_rectangle(((w - tw) / 2 - 36, yy - 14, (w + tw) / 2 + 36, yy + f.size + 26), 40, fill=LIME + (255,))
                ld.text(((w - tw) / 2, yy), text, font=f, fill=fill)
                layer.putalpha(layer.getchannel("A").point(lambda v: int(v * a)))
                im.alpha_composite(layer)
            top = h * (0.30 if tall else 0.24)
            big = font(150 if tall else 170)
            if tall:
                rise("FISI", big, top, FG + (255,), 0.0)
                rise("ABSCHLUSSARBEIT", font(132), top + 160, FG + (255,), 0.12)
                rise("BETA KOMMT.", big, top + 330, LIME + (255,), 0.45)
                rise(NAME, mid, top + 620, MUTED + (255,), 0.9)
                rise(SITE, font(64, BOLD), top + 720, (0, 0, 0, 255), 1.1, box=True)
            else:
                rise("FISI ABSCHLUSSARBEIT", big, top, FG + (255,), 0.0)
                rise("BETA KOMMT.", big, top + 190, LIME + (255,), 0.4)
                rise(NAME, mid, top + 450, MUTED + (255,), 0.85)
                rise(SITE, font(60, BOLD), top + 540, (0, 0, 0, 255), 1.05, box=True)
        flash = min((t - c0 for c0 in cuts if 0 <= t - c0 < 0.13), default=None)
        if flash is not None:
            im.alpha_composite(Image.new("RGBA", size, (255, 255, 255, int(70 * (1 - flash / 0.13)))))
        try:
            proc.stdin.write(im.tobytes())
        except BrokenPipeError:      # base video is a few frames shorter than the plan
            break
    try:
        proc.stdin.close()
    except BrokenPipeError:
        pass
    if proc.wait():
        sys.exit("overlay pass failed")
    return out


def finish(pic, sound, name):
    OUT.mkdir(exist_ok=True)
    out = OUT / f"{name}.mp4"
    run("ffmpeg", "-y", "-v", "error", "-i", pic, "-i", sound, "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", out)
    return out


def build(kind):
    tall = kind == "short"
    size = (1080, 1920) if tall else (1920, 1080)
    plan = SHORT if tall else LONG
    parts, starts, caps, cuts, badges, t = [], [], [], [], [], 0.0
    for k, seg in enumerate(plan):
        vo, gap = seg["vo"], seg.get("gap", 0.55)
        total = dur(S / "vo" / f"{vo}.mp3") + gap
        starts.append((vo, t + 0.2))
        caps += cues(vo, seg["caps"], t + 0.2, seg.get("big", False))
        if seg.get("badge"):
            badges.append((t, t + total, seg["badge"]))
        pieces = seg["pieces"]
        for i, p in enumerate(pieces):
            cuts.append(t + i * total / len(pieces))
            if p == "pdf":
                parts.append(still(pdf_card(size), total / len(pieces), f"{kind}-{k}-{i}"))
            else:
                src, a, n = p[:3]
                parts.append(footage(src, a, n, total / len(pieces), size, f"{kind}-{k}-{i}", pan=p[3] if tall else None,
                                     dark=-0.22 if seg.get("big") else -0.05))
        t += total
    end_at, end_vo = t, "s3" if tall else "l7"
    end_len = dur(S / "vo" / f"{end_vo}.mp3") + 2.4
    starts.append((end_vo, t + 0.5))
    bgp = S / f"bg-{kind}.png"
    Image.new("RGB", size, BG).save(bgp)
    parts.append(still(bgp, end_len, f"{kind}-end"))
    cuts.append(end_at)
    total = end_at + end_len
    first = dur(S / "vo" / f"{plan[0]['vo']}.mp3") + plan[0].get("gap", 0.55)
    cfg = {"drone": [[0, first]], "hit": [first, end_at],
           "music": {"from": first, "to": end_at, "bpm": 118 if tall else 108, "build_from": first + (end_at - first) * 0.3,
                     "riser": [max(first, end_at - (3.2 if tall else 7)), end_at]},
           "outro": [[end_at, total]]}
    if not tall:
        cfg["heartbeat"] = [[0.3, first, 70]]
    pic = overlay(join(parts, kind), size, total, caps, [c for c in cuts if c > 0.2], badges, end_at, kind)
    sound = mix(kind, total, starts, cfg, cuts[1:])
    print(finish(pic, sound, f"fisi-abschlussarbeit-beta-{'9x16' if tall else '16x9'}"), f"{total:.1f}s")


A, D, P, F = "01-antrag.mov", "02-dokumentation.mov", "03-pruefen.mov", "06-fachgespraech-fehler.mov"
LONG = [
    {"vo": "l1", "big": True, "caps": [["ABSCHLUSSPROJEKT.", "*40 STUNDEN.*"], ["UND EIN AUSSCHUSS,", "DER *JEDE ZAHL*", "NACHRECHNET."]],
     "pieces": [(A, 60, 18), (P, 31, 14), (F, 100, 30)]},
    {"vo": "l2", "badge": "01 · NACHRECHNEN", "caps": [["DIESE OBERFLÄCHE", "RECHNET *VORHER* NACH.", "ZEITPLAN.", "STUNDENRAHMEN.", "*AMORTISATION.*"],
                                                       ["AUF DEINEM RECHNER.", "*OHNE KI.*"]],
     "pieces": [(A, 478, 14), (D, 60, 35), (D, 95, 35)]},
    {"vo": "l3", "badge": "02 · SCHREIBEN", "caps": [["UND WENN DU WILLST,", "LIEST EINE *KI* MIT."],
                                                    ["WIE EIN *PRÜFER*,", "DER DIR SAGT,", "WO DEINE BEGRÜNDUNG", "*NICHT TRÄGT.*"]],
     "pieces": [(D, 262, 70), (D, 340, 90), (P, 350, 60)]},
    {"vo": "l4", "badge": "03 · PRÜFEN", "caps": [["*ERFUNDEN* WIRD NICHTS.", "WAS FEHLT,", "BLEIBT *OFFEN* STEHEN."], ["BIS DU ES *BELEGST.*"]],
     "pieces": [(P, 31, 13), (P, 44, 14)]},
    {"vo": "l5", "badge": "04 · FACHGESPRÄCH", "caps": [["AM ENDE ÜBST DU", "DAS *FACHGESPRÄCH.*"], ["FALSCHE ANTWORTEN", "GEHEN *NICHT DURCH.*"]],
     "pieces": [(F, 60, 40), (F, 100, 46)]},
    {"vo": "l6", "badge": "05 · ABGABE", "caps": [["SCHREIBEN MUSST DU", "*SELBST.*"], ["ABER NICHT MEHR", "*ALLEIN.*"]], "pieces": ["pdf"]},
]
SHORT = [
    {"vo": "s1", "big": True, "caps": [["DEIN", "ABSCHLUSSPROJEKT."], ["*40 STUNDEN.*"]],
     "pieces": [(A, 60, 18, (560, 620)), (P, 31, 14, (566, 610))]},
    {"vo": "s2", "caps": [["*NACHGERECHNET.*", "*GEPRÜFT.*", "*HINTERFRAGT.*"], ["BEVOR ES", "DIE *IHK* TUT."]],
     "pieces": [(A, 478, 14, (566, 610)), (P, 36, 16, (566, 610)), (F, 100, 46, (560, 620))]},
]

build(sys.argv[1])
