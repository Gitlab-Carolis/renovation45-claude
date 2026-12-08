#!/usr/bin/env python3
"""r45video — montage de vidéos de chantier, 100 % local et gratuit.

Rénovation 45 FREE SKILLS. Licence : MIT (voir LICENSE du pack).
Dépendances obligatoires : FFmpeg et FFprobe (LGPL/GPL, gratuits).
Dépendances facultatives : auto-editor (Unlicense), faster-whisper (MIT).

Règles de sécurité appliquées par le script :
- les fichiers d'origine ne sont JAMAIS modifiés ni écrasés ;
- un fichier de sortie existant n'est jamais écrasé (sauf --ecraser) ;
- aucune donnée n'est envoyée sur Internet (sauf le premier téléchargement
  du modèle faster-whisper, fait par la bibliothèque elle-même).

Aide : python r45video.py --help   puis   python r45video.py <commande> --help
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".3gp", ".webm"}
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".heic"}
FORMATS = {"9x16": (1080, 1920), "16x9": (1920, 1080), "1x1": (1080, 1080)}
FPS = 30
CRF = 20
LOUDNESS = "loudnorm=I=-14:TP=-1.5:LRA=11"
HDR_TRANSFERS = {"smpte2084", "arib-std-b67"}
TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
LUMA_TARGET = 110.0
SHORT_CLIP_S = 2.0
CTA_Y = 0.40  # bandeau d'appel à l'action au-dessus du centre : jamais sur les sous-titres (bas de l'image)


class R45Error(Exception):
    """Erreur expliquée à l'utilisateur, sans trace technique."""


# ---------------------------------------------------------------- utilitaires
def run(cmd: list[str], cwd: Path | None = None) -> subprocess.CompletedProcess:
    proc = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        tail = "\n".join(proc.stderr.strip().splitlines()[-8:])
        raise R45Error(f"La commande {cmd[0]} a échoué :\n{tail}")
    return proc


def need(tool: str) -> str:
    path = shutil.which(tool)
    if not path:
        raise R45Error(f"{tool} est introuvable. Voir 07-INSTALLATION.md.")
    return path


def safe_output(src: Path | None, out: Path, overwrite: bool) -> Path:
    out = out.resolve()
    if src is not None and out == src.resolve():
        raise R45Error("La sortie doit être différente de l'original (original protégé).")
    if out.exists() and not overwrite:
        raise R45Error(f"{out.name} existe déjà. Choisissez un autre nom ou ajoutez --ecraser.")
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


def existing(path: str) -> Path:
    p = Path(path)
    if not p.exists():
        raise R45Error(f"Fichier introuvable : {path}")
    return p


def ffmpeg(args: list[str], cwd: Path | None = None) -> None:
    run([need("ffmpeg"), "-hide_banner", "-loglevel", "error", "-y", *args], cwd=cwd)


def encode_args(with_audio: bool = True) -> list[str]:
    video = ["-c:v", "libx264", "-preset", "medium", "-crf", str(CRF),
             "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart"]
    return video + (["-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2"] if with_audio else ["-an"])


# --------------------------------------------------------------- analyse
def probe(path: Path) -> dict:
    out = run([need("ffprobe"), "-v", "error", "-show_streams", "-show_format",
               "-of", "json", str(path)]).stdout
    data = json.loads(out)
    video = next((s for s in data["streams"] if s.get("codec_type") == "video"), None)
    if video is None:
        raise R45Error(f"{path.name} ne contient pas d'image.")
    has_audio = any(s.get("codec_type") == "audio" for s in data["streams"])
    rotation = 0
    for side in video.get("side_data_list", []) or []:
        rotation = int(side.get("rotation", rotation) or 0)
    w, h = int(video["width"]), int(video["height"])
    if abs(rotation) in (90, 270):
        w, h = h, w
    return {
        "fichier": path.name, "duree_s": round(float(data["format"].get("duration", 0) or 0), 2),
        "largeur": w, "hauteur": h, "orientation": "vertical" if h > w else "horizontal",
        "codec": video.get("codec_name"), "ips": video.get("avg_frame_rate"),
        "ips_variable": video.get("avg_frame_rate") != video.get("r_frame_rate"),
        "hdr": video.get("color_transfer") in HDR_TRANSFERS, "son": has_audio,
    }


def measure_quality(path: Path) -> tuple[float, float]:
    """Luminosité moyenne (0-255) et flou moyen, mesurés sur 1 image/s réduite."""
    vf = ("fps=1,scale=320:-2,signalstats,blurdetect,"
          "metadata=print:file=-")
    out = run([need("ffmpeg"), "-hide_banner", "-loglevel", "error", "-i", str(path),
               "-vf", vf, "-an", "-f", "null", "-"]).stdout
    yavg = [float(x) for x in re.findall(r"lavfi\.signalstats\.YAVG=([\d.]+)", out)]
    blur = [float(x) for x in re.findall(r"lavfi\.blur=([\d.]+)", out)]
    mean = lambda xs: round(sum(xs) / len(xs), 1) if xs else 0.0  # noqa: E731
    return mean(yavg), mean(blur)


def verdict(info: dict, luma: float, blur: float) -> str:
    notes = []
    if info["duree_s"] < SHORT_CLIP_S:
        notes.append("trop court")
    if luma and luma < 60:
        notes.append("sombre")
    if luma > 200:
        notes.append("surexposé")
    if blur > 8:
        notes.append("flou probable")
    return ", ".join(notes) or "OK"


def cmd_inventaire(a: argparse.Namespace) -> None:
    folder = existing(a.dossier)
    out = safe_output(None, Path(a.sortie), a.ecraser)
    files = sorted(p for p in folder.rglob("*") if p.suffix.lower() in VIDEO_EXT)
    if not files:
        raise R45Error("Aucune vidéo trouvée dans ce dossier.")
    rows = []
    for f in files:
        info = probe(f)
        luma, blur = measure_quality(f) if not a.rapide else (0.0, 0.0)
        rows.append({**info, "chemin": str(f.relative_to(folder)), "luminosite": luma,
                     "flou": blur, "verdict": verdict(info, luma, blur)})
        print(f"  {info['fichier']:40} {info['duree_s']:7}s {info['orientation']:10} {rows[-1]['verdict']}")
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter=";")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Inventaire de {len(rows)} rushs écrit dans {out}")


# --------------------------------------------------------------- préparation
def fit_filter(w: int, h: int) -> str:
    """Remplit le cadre WxH : image entière au centre, fond flouté derrière."""
    return (f"split=2[bgsrc][fgsrc];"
            f"[bgsrc]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=24:2[bg];"
            f"[fgsrc]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,fps={FPS},format=yuv420p")


def source_inputs(path: Path, image_seconds: float) -> list[str]:
    if path.suffix.lower() in IMAGE_EXT:
        return ["-loop", "1", "-t", str(image_seconds), "-i", str(path)]
    return ["-i", str(path)]


def cmd_preparer(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    w, h = FORMATS[a.format]
    is_image = src.suffix.lower() in IMAGE_EXT
    info = None if is_image else probe(src)
    pre = TONEMAP + "," if info and info["hdr"] else ""
    graph = f"[0:v]{pre}{fit_filter(w, h)}[v]"
    args = source_inputs(src, a.duree_image)
    if is_image or not info["son"]:
        args += ["-f", "lavfi", "-t", str(a.duree_image if is_image else info["duree_s"]),
                 "-i", "anullsrc=r=48000:cl=stereo"]
        amap = "1:a"
    else:
        amap = "0:a:0"
    ffmpeg([*args, "-filter_complex", graph, "-map", "[v]", "-map", amap,
            "-shortest", *encode_args(), str(out)])
    print(f"Clip préparé ({a.format}, {FPS} i/s, SDR, son garanti) : {out}")


# --------------------------------------------------------------- coupe
def silent_segments(src: Path, noise_db: int, min_s: float) -> list[tuple[float, float]]:
    err = subprocess.run([need("ffmpeg"), "-hide_banner", "-i", str(src), "-af",
                          f"silencedetect=noise={noise_db}dB:d={min_s}", "-f", "null", "-"],
                         capture_output=True, text=True, errors="replace").stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(starts, ends + [float("inf")] * (len(starts) - len(ends))))


def keep_segments(duration: float, silences: list[tuple[float, float]], margin: float) -> list[tuple[float, float]]:
    keep, cursor = [], 0.0
    for start, end in silences:
        a, b = cursor, min(start + margin, duration)
        if b - a > 0.05:
            keep.append((round(a, 3), round(b, 3)))
        cursor = max(cursor, min(end - margin, duration))
    if duration - cursor > 0.05:
        keep.append((round(cursor, 3), round(duration, 3)))
    return keep


def cut_with_ffmpeg(src: Path, out: Path, a: argparse.Namespace) -> None:
    info = probe(src)
    if not info["son"]:
        raise R45Error("Pas de son : la coupe des silences est impossible. Essayez --mode mouvement avec auto-editor.")
    keep = keep_segments(info["duree_s"], silent_segments(src, a.seuil_db, a.silence_min), a.marge)
    if not keep:
        raise R45Error("Tout le clip est silencieux : rien à garder.")
    expr = "+".join(f"between(t,{s},{e})" for s, e in keep)
    ffmpeg(["-i", str(src), "-vf", f"select='{expr}',setpts=N/FRAME_RATE/TB",
            "-af", f"aselect='{expr}',asetpts=N/SR/TB", *encode_args(), str(out)])
    kept = sum(e - s for s, e in keep)
    print(f"Coupe FFmpeg : {info['duree_s']}s -> {kept:.1f}s ({len(keep)} morceaux gardés)")


def cmd_couper(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    editor = shutil.which("auto-editor")
    if editor and not a.sans_auto_editor:
        method = "audio" if a.mode == "silences" else "motion"
        run([editor, str(src), "--edit", method, "--margin", f"{a.marge}sec",
             "--no-open", "-o", str(out)])
        print(f"Coupe auto-editor ({method}) : {out}")
        return
    if a.mode == "mouvement":
        raise R45Error("Le mode mouvement demande auto-editor (voir 07-INSTALLATION.md).")
    cut_with_ffmpeg(src, out, a)


# --------------------------------------------------------------- image et son
def cmd_stabiliser(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    filters = run([need("ffmpeg"), "-hide_banner", "-filters"]).stdout
    audio = ["-c:a", "copy"] if probe(src)["son"] else ["-an"]
    if "vidstabdetect" not in filters:
        ffmpeg(["-i", str(src), "-vf", "deshake", *encode_args(False)[:-1], *audio, str(out)])
        print(f"Stabilisation simple (deshake, vid.stab absent) : {out}")
        return
    with tempfile.TemporaryDirectory() as tmp:
        ffmpeg(["-i", str(src.resolve()), "-vf", f"vidstabdetect=shakiness={a.force}:accuracy=15:result=t.trf",
                "-f", "null", "-"], cwd=Path(tmp))
        ffmpeg(["-i", str(src.resolve()), "-vf",
                f"vidstabtransform=input=t.trf:smoothing={a.lissage}:zoom=2,unsharp=5:5:0.8:3:3:0.4",
                *encode_args(False)[:-1], *audio, str(out)], cwd=Path(tmp))
    print(f"Stabilisation vid.stab (2 passes) : {out}")


def cmd_corriger(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    luma, _ = measure_quality(src)
    gain = max(-0.15, min(0.15, (LUMA_TARGET - luma) / 255 * 0.8)) if luma else 0.0
    vf = f"eq=brightness={gain:.3f}:contrast={a.contraste}:saturation={a.saturation}"
    info = probe(src)
    af = ["-af", f"highpass=f=80,afftdn=nf={a.debruitage},{LOUDNESS}"] if info["son"] else []
    ffmpeg(["-i", str(src), "-vf", vf, *af, *encode_args(info["son"]), str(out)])
    print(f"Couleur (luminosité {luma} -> correction {gain:+.3f}) et son nettoyés : {out}")


# --------------------------------------------------------------- sous-titres
def srt_time(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def load_fixes(path: str | None) -> list[tuple[str, str]]:
    if not path:
        return []
    fixes = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if "=>" in line and not line.lstrip().startswith("#"):
            wrong, right = line.split("=>", 1)
            fixes.append((wrong.strip(), right.strip()))
    return fixes


def apply_fixes(text: str, fixes: list[tuple[str, str]]) -> str:
    for wrong, right in fixes:
        text = re.sub(rf"\b{re.escape(wrong)}\b", right, text, flags=re.IGNORECASE)
    return text


def load_audio_16k(src: Path):
    """Son en 16 kHz mono float32, décodé par FFmpeg (évite les incompatibilités de PyAV)."""
    import numpy as np  # installé avec faster-whisper
    proc = subprocess.run([need("ffmpeg"), "-nostdin", "-loglevel", "error", "-i", str(src), "-vn",
                           "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    if proc.returncode != 0 or not proc.stdout:
        raise R45Error(f"Impossible d'extraire le son de {src.name}.")
    return np.frombuffer(proc.stdout, dtype=np.float32)


def cmd_soustitres(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError as exc:
        raise R45Error("faster-whisper n'est pas installé : pip install faster-whisper") from exc
    if not probe(src)["son"]:
        raise R45Error("Cette vidéo n'a pas de son : rien à sous-titrer.")
    model = WhisperModel(a.modele, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(load_audio_16k(src), language="fr", beam_size=5, vad_filter=True)
    fixes = load_fixes(a.corrections)
    lines = []
    for i, seg in enumerate(segments, 1):
        text = apply_fixes(seg.text.strip(), fixes)
        lines.append(f"{i}\n{srt_time(seg.start)} --> {srt_time(seg.end)}\n{text}\n")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{len(lines)} sous-titres écrits dans {out}. RELISEZ-LES avant publication.")


# --------------------------------------------------------------- avant / après
def label(text: str, y: str) -> str:
    return (f"drawtext=text='{text}':fontcolor=white:fontsize=64:box=1:boxcolor=black@0.55:"
            f"boxborderw=18:x=(w-text_w)/2:y={y}")


def duration_of(path: Path, image_seconds: float) -> float:
    return image_seconds if path.suffix.lower() in IMAGE_EXT else probe(path)["duree_s"]


def before_after_graph(style: str, w: int, h: int, d1: float, fade: float) -> str:
    if style == "cote":
        if h > w:  # vertical : avant en haut, après en bas
            cell = f"scale={w}:{h // 2}:force_original_aspect_ratio=increase,crop={w}:{h // 2},setsar=1"
            stack = "vstack"
        else:
            cell = f"scale={w // 2}:{h}:force_original_aspect_ratio=increase,crop={w // 2}:{h},setsar=1"
            stack = "hstack"
        return (f"[0:v]{cell},{label('AVANT', '40')}[a];[1:v]{cell},{label('APRÈS', '40')}[b];"
                f"[a][b]{stack}=inputs=2:shortest=1,fps={FPS},format=yuv420p[v]")
    cell = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1,fps={FPS}"
    transition = "wiperight" if style == "volet" else "fade"
    return (f"[0:v]{cell},{label('AVANT', '80')}[a];[1:v]{cell},{label('APRÈS', '80')}[b];"
            f"[a][b]xfade=transition={transition}:duration={fade}:offset={max(d1 - fade, 0):.3f},format=yuv420p[v]")


def cmd_avantapres(a: argparse.Namespace) -> None:
    before, after = existing(a.avant), existing(a.apres)
    out = safe_output(before, Path(a.sortie), a.ecraser)
    w, h = FORMATS[a.format]
    d1 = duration_of(before, a.duree_image)
    graph = before_after_graph(a.style, w, h, d1, a.fondu)
    ffmpeg([*source_inputs(before, a.duree_image), *source_inputs(after, a.duree_image),
            "-filter_complex", graph, "-map", "[v]", *encode_args(False), str(out)])
    print(f"Avant/après ({a.style}, {a.format}) : {out}")


# --------------------------------------------------------------- assemblage
def cmd_assembler(a: argparse.Namespace) -> None:
    clips = [existing(c) for c in a.clips]
    if len(clips) < 2:
        raise R45Error("Il faut au moins deux clips (préparés avec la commande preparer).")
    out = safe_output(None, Path(a.sortie), a.ecraser)
    infos = [probe(c) for c in clips]
    sizes = {(i["largeur"], i["hauteur"]) for i in infos}
    if len(sizes) > 1 or not all(i["son"] for i in infos):
        raise R45Error("Clips de tailles différentes ou sans son : passez-les d'abord par 'preparer'.")
    d, acc, parts = a.transition, infos[0]["duree_s"], []
    vprev, aprev = "[0:v]", "[0:a]"
    for k, info in enumerate(infos[1:], 1):
        offset = max(acc - d, 0)
        parts.append(f"{vprev}[{k}:v]xfade=transition={a.effet}:duration={d}:offset={offset:.3f}[v{k}]")
        parts.append(f"{aprev}[{k}:a]acrossfade=d={d}[a{k}]")
        vprev, aprev, acc = f"[v{k}]", f"[a{k}]", acc + info["duree_s"] - d
    args = [x for c in clips for x in ("-i", str(c))]
    ffmpeg([*args, "-filter_complex", ";".join(parts), "-map", vprev, "-map", aprev,
            *encode_args(), str(out)])
    print(f"{len(clips)} clips assemblés ({acc:.1f}s, transition {a.effet}) : {out}")


# --------------------------------------------------------------- habillage
def burn_subtitles(srt: Path, tmp: Path) -> str:
    shutil.copy(srt, tmp / "st.srt")
    style = ("FontName=DejaVu Sans,FontSize=13,Bold=1,PrimaryColour=&H00FFFFFF,"
             "OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,MarginV=70,Alignment=2")
    return f",subtitles=st.srt:force_style='{style}'"


def cmd_habiller(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser).resolve()
    info = probe(src)
    w, h = info["largeur"], info["hauteur"]
    start = max(info["duree_s"] - a.duree_cta, 0)
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        subs = burn_subtitles(existing(a.srt), tmp) if a.srt else ""
        cta = ""
        if a.cta:
            (tmp / "cta.txt").write_text(a.cta, encoding="utf-8")
            cta = (f",drawtext=textfile=cta.txt:fontcolor=white:fontsize={max(w // 22, 28)}:box=1:"
                   f"boxcolor=0x1F4E79@0.85:boxborderw=26:x=(w-text_w)/2:y=h*{CTA_Y}:"
                   f"enable='gte(t,{start:.2f})'")
        inputs = ["-i", str(src.resolve())]
        if a.logo:
            inputs += ["-i", str(existing(a.logo).resolve())]
            graph = (f"[1:v]scale={int(w * a.taille_logo)}:-1[lg];[0:v][lg]overlay=W-w-{w // 27}:{h // 40}"
                     f"{subs}{cta}[v]")
        else:
            graph = f"[0:v]null{subs}{cta}[v]"
        amap = ["-map", "0:a:0"] if info["son"] else []
        ffmpeg([*inputs, "-filter_complex", graph, "-map", "[v]", *amap,
                *encode_args(info["son"]), str(out)], cwd=tmp)
    print(f"Habillage (logo, sous-titres, appel à l'action) : {out}")


def cmd_flouter(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    x, y, w, h = (int(v) for v in a.zone.split(","))
    when = f":enable='between(t,{a.debut},{a.fin})'" if a.fin else ""
    graph = (f"[0:v]split[base][z];[z]crop={w}:{h}:{x}:{y},boxblur=25:3[b];"
             f"[base][b]overlay={x}:{y}{when}[v]")
    info = probe(src)
    amap = ["-map", "0:a:0", "-c:a", "copy"] if info["son"] else ["-an"]
    ffmpeg(["-i", str(src), "-filter_complex", graph, "-map", "[v]", *amap,
            *encode_args(False)[:-1], str(out)])
    print(f"Zone {a.zone} floutée (plaque, adresse, visage, document) : {out}")


# --------------------------------------------------------------- export et contrôle
def cmd_exporter(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    out = safe_output(src, Path(a.sortie), a.ecraser)
    w, h = FORMATS[a.format]
    info = probe(src)
    if (info["hauteur"] > info["largeur"]) != (h > w):
        print("ATTENTION : changement d'orientation. Le logo, le bandeau et les sous-titres déjà incrustés "
              "seront réduits. Pour un résultat propre, refaites preparer → assembler → habiller dans ce format.")
    af = ["-af", LOUDNESS] if info["son"] else []
    ffmpeg(["-i", str(src), "-filter_complex", f"[0:v]{fit_filter(w, h)}[v]", "-map", "[v]",
            *(["-map", "0:a:0"] if info["son"] else []), *af, *encode_args(info["son"]), str(out)])
    print(f"Export {a.format} ({w}x{h}, H.264, son -14 LUFS) : {out}")


def cmd_controle(a: argparse.Namespace) -> None:
    src = existing(a.entree)
    info = probe(src)
    err = subprocess.run([need("ffmpeg"), "-hide_banner", "-i", str(src), "-vf",
                          "blackdetect=d=0.5:pix_th=0.10", "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True, errors="replace").stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    blacks = re.findall(r"black_start:([\d.]+)", err)
    problems = []
    if info["duree_s"] > a.duree_max:
        problems.append(f"durée {info['duree_s']}s > {a.duree_max}s")
    if lufs and abs(float(lufs[-1]) + 14) > 3:
        problems.append(f"volume {lufs[-1]} LUFS (cible -14)")
    if blacks:
        problems.append(f"écran noir à {', '.join(blacks[:3])}s")
    print(json.dumps({**info, "volume_lufs": float(lufs[-1]) if lufs else None,
                      "problemes": problems or ["aucun"]}, ensure_ascii=False, indent=2))
    print("Rappel : relire les sous-titres, vérifier qu'aucun client ni adresse n'est reconnaissable.")


def cmd_doctor(_: argparse.Namespace) -> None:
    rows = []
    for tool in ("ffmpeg", "ffprobe", "auto-editor"):
        path = shutil.which(tool)
        rows.append((tool, "OK" if path else ("MANQUANT" if tool != "auto-editor" else "facultatif, absent")))
    if shutil.which("ffmpeg"):
        filters = run(["ffmpeg", "-hide_banner", "-filters"]).stdout
        for flt in ("vidstabdetect", "subtitles", "drawtext", "xfade", "loudnorm", "zscale", "afftdn"):
            rows.append((f"filtre {flt}", "OK" if f" {flt} " in filters else "absent"))
    try:
        import faster_whisper  # type: ignore  # noqa: F401
        rows.append(("faster-whisper", "OK"))
    except ImportError:
        rows.append(("faster-whisper", "facultatif, absent (sous-titres)"))
    for name, state in rows:
        print(f"  {name:22} {state}")


# --------------------------------------------------------------- interface
def common(p: argparse.ArgumentParser, with_out: bool = True) -> None:
    p.add_argument("entree", help="fichier d'entrée (jamais modifié)")
    if with_out:
        p.add_argument("sortie", help="nouveau fichier de sortie")
        p.add_argument("--ecraser", action="store_true", help="autoriser à écraser une SORTIE existante")


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="r45video", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor", help="vérifier les outils installés").set_defaults(fn=cmd_doctor)
    p = sub.add_parser("inventaire", help="lister et noter les rushs d'un dossier")
    p.add_argument("dossier"); p.add_argument("sortie"); p.add_argument("--ecraser", action="store_true")
    p.add_argument("--rapide", action="store_true", help="sans mesure de luminosité/flou")
    p.set_defaults(fn=cmd_inventaire)
    p = sub.add_parser("preparer", help="normaliser un rush ou une photo (format, 30 i/s, SDR, son)")
    common(p); p.add_argument("--format", choices=FORMATS, default="9x16")
    p.add_argument("--duree-image", type=float, default=3.0); p.set_defaults(fn=cmd_preparer)
    p = sub.add_parser("couper", help="retirer silences (ou plans immobiles avec auto-editor)")
    common(p); p.add_argument("--mode", choices=["silences", "mouvement"], default="silences")
    p.add_argument("--marge", type=float, default=0.2); p.add_argument("--seuil-db", type=int, default=-35)
    p.add_argument("--silence-min", type=float, default=0.6)
    p.add_argument("--sans-auto-editor", action="store_true"); p.set_defaults(fn=cmd_couper)
    p = sub.add_parser("stabiliser", help="stabiliser une vidéo tremblée")
    common(p); p.add_argument("--force", type=int, default=5, choices=range(1, 11))
    p.add_argument("--lissage", type=int, default=30); p.set_defaults(fn=cmd_stabiliser)
    p = sub.add_parser("corriger", help="luminosité, couleurs et son")
    common(p); p.add_argument("--contraste", type=float, default=1.05)
    p.add_argument("--saturation", type=float, default=1.10)
    p.add_argument("--debruitage", type=int, default=-25); p.set_defaults(fn=cmd_corriger)
    p = sub.add_parser("soustitres", help="sous-titres français (faster-whisper, local)")
    common(p); p.add_argument("--modele", default="small")
    p.add_argument("--corrections", help="fichier mot_faux => mot_juste"); p.set_defaults(fn=cmd_soustitres)
    p = sub.add_parser("avantapres", help="vidéo avant/après (photos ou vidéos)")
    p.add_argument("avant"); p.add_argument("apres"); p.add_argument("sortie")
    p.add_argument("--style", choices=["cote", "volet", "fondu"], default="volet")
    p.add_argument("--format", choices=FORMATS, default="9x16")
    p.add_argument("--duree-image", type=float, default=3.0); p.add_argument("--fondu", type=float, default=1.0)
    p.add_argument("--ecraser", action="store_true"); p.set_defaults(fn=cmd_avantapres)
    p = sub.add_parser("assembler", help="enchaîner des clips préparés avec transitions")
    p.add_argument("sortie"); p.add_argument("clips", nargs="+")
    p.add_argument("--transition", type=float, default=0.5)
    p.add_argument("--effet", default="fade", help="fade, wipeleft, slideup, circleopen…")
    p.add_argument("--ecraser", action="store_true"); p.set_defaults(fn=cmd_assembler)
    p = sub.add_parser("habiller", help="logo, sous-titres incrustés, appel à l'action final")
    common(p); p.add_argument("--logo"); p.add_argument("--srt"); p.add_argument("--cta")
    p.add_argument("--duree-cta", type=float, default=4.0); p.add_argument("--taille-logo", type=float, default=0.18)
    p.set_defaults(fn=cmd_habiller)
    p = sub.add_parser("flouter", help="flouter une zone (plaque, adresse, visage, document)")
    common(p); p.add_argument("--zone", required=True, help="x,y,largeur,hauteur en pixels")
    p.add_argument("--debut", type=float, default=0); p.add_argument("--fin", type=float)
    p.set_defaults(fn=cmd_flouter)
    p = sub.add_parser("exporter", help="export final 9x16, 16x9 ou 1x1")
    common(p); p.add_argument("--format", choices=FORMATS, default="9x16"); p.set_defaults(fn=cmd_exporter)
    p = sub.add_parser("controle", help="contrôle qualité avant publication")
    common(p, with_out=False); p.add_argument("--duree-max", type=float, default=90)
    p.set_defaults(fn=cmd_controle)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        args.fn(args)
    except R45Error as exc:
        print(f"ERREUR : {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
