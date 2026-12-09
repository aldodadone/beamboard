"""Porta BeamBoard sulla palette B e sui caratteri del sito.

Stesso risultato in locale e su GitHub: mappa i colori vecchi, sostituisce
Fredoka e Nunito con Space Grotesk e Inter, scarica i nuovi caratteri.
"""
import json
import urllib.request
from pathlib import Path

RADICE = Path.cwd()
NL = chr(10)

COLORI = {
    "#FBF6EC": "#F7F6F3", "#2B2240": "#16233B", "#E4572E": "#1D3557",
    "#B83F1C": "#7C5E22", "#17A398": "#1F6A63", "#0E7C73": "#1D4E4A",
    "#F3B33D": "#A9853F", "#FDE9C2": "#F3EDE2", "#D3F0EC": "#E7EEEB",
    "#FAD9CC": "#E8EDF3", "#E7DBC5": "#DEDCD5", "#CDC3DB": "#9FAABB",
    "#4A4064": "#2C3A4C", "#F4A68E": "#E0B96B", "#3D3356": "#1A2737",
    "#675C7C": "#4C586B", "#6E6382": "#7E8A9A", "#FFFAF1": "#FFFFFF",
    "#F5EDDD": "#F1F0EC", "#EFE6D6": "#EFEDE7", "#E2D5BF": "#E4E1D8",
    "#342A4B": "#1A2737", "#1F1830": "#0C1420", "#7FD8CF": "#7FB3AC",
    "#FFD166": "#C9A75C", "#FFF4D6": "#F3EDE2", "#FBECEA": "#F3EDE2",
    "#EEF1F2": "#F1F0EC", "#22332F": "#16233B", "#2C423C": "#2A2318",
    "#E9EFE9": "#F7F6F3", "#9DB0A8": "#4C586B", "#F2D06B": "#A9853F",
    "#2F6F5E": "#1F6A63", "#E2EFEA": "#E7EEEB", "#B0443B": "#7C5E22",
    "#2E7D5B": "#1F6A63", "#1F2A33": "#16233B", "#5E6A73": "#4C586B",
    "#DCE3E6": "#DEDCD5", "#111715": "#121A26", "#1A2320": "#16202E",
    "#202B28": "#1A2737", "#E4EBE7": "#F1F0EC", "#9DABA5": "#9FAABB",
    "#2C3834": "#2C3A4C", "#15211E": "#0C1420", "#1F302B": "#1A2737",
    "#57A68C": "#7FB3AC", "#1F3530": "#1B2A2A", "#0D1412": "#0C1420",
    "#E8897F": "#E0B96B", "#2C1B19": "#2A2318", "#6CC59B": "#7FB3AC",
}

LATINO = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATINO_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"

FACCE = []
for famiglia, peso, nome in (
    ("Space Grotesk", 600, "space-grotesk"),
    ("Inter", 400, "inter"), ("Inter", 600, "inter"), ("Inter", 700, "inter"),
):
    for suffisso, rng in (("latin", LATINO), ("latin-ext", LATINO_EXT)):
        FACCE.append(
            '@font-face{font-family:"' + famiglia + '";font-weight:' + str(peso)
            + ';font-display:swap;src:url(fonts/' + nome + "-" + suffisso + "-"
            + str(peso) + '-normal.woff2) format("woff2");unicode-range:' + rng + '}'
        )
FACCE = NL.join(FACCE)


def colore(testo):
    for vecchio, nuovo in COLORI.items():
        testo = testo.replace(vecchio, nuovo)
        testo = testo.replace(vecchio.lower(), nuovo)
    return testo


def css():
    for nome in ("beamboard.css", "pagine.css"):
        p = RADICE / "css" / nome
        s = p.read_text(encoding="utf-8")
        righe = []
        for riga in s.split(NL):
            bassa = riga.lower()
            if riga.startswith("@font-face") and ("fredoka" in bassa or "nunito" in bassa):
                continue
            righe.append(riga)
        s = NL.join(righe)
        s = colore(s)
        s = s.replace(
            '--font:ui-rounded,"SF Pro Rounded","Nunito","Varela Round",system-ui,-apple-system,"Segoe UI",sans-serif;',
            '--font:Inter,"Segoe UI",Arial,sans-serif; --titoli:"Space Grotesk","Segoe UI",Arial,sans-serif;',
        )
        s = s.replace('--font:Nunito,"Segoe UI",Arial,sans-serif; --titoli:Fredoka,"Trebuchet MS",sans-serif;',
                      '--font:Inter,"Segoe UI",Arial,sans-serif; --titoli:"Space Grotesk","Segoe UI",Arial,sans-serif;')
        s = s.replace('font-family:var(--titoli);font-weight:500', 'font-family:var(--titoli);font-weight:600')
        s = s.replace('Fredoka,"Trebuchet MS",sans-serif', '"Space Grotesk","Segoe UI",Arial,sans-serif')
        s = s.replace('Nunito,"Segoe UI",Arial,sans-serif', 'Inter,"Segoe UI",Arial,sans-serif')
        if FACCE.split(NL)[0] not in s:
            s = FACCE + NL + s
        p.write_text(s, encoding="utf-8")


def html():
    for nome in ("index.html", "aiuto.html", "crediti.html"):
        p = RADICE / nome
        s = p.read_text(encoding="utf-8")
        s = colore(s)
        s = s.replace("Fredoka", "Space Grotesk").replace("Nunito", "Inter")
        p.write_text(s, encoding="utf-8")


NUOVI_FONT = [
    "inter-latin-400-normal.woff2",
    "inter-latin-600-normal.woff2",
    "inter-latin-700-normal.woff2",
    "inter-latin-ext-400-normal.woff2",
    "inter-latin-ext-600-normal.woff2",
    "inter-latin-ext-700-normal.woff2",
    "space-grotesk-latin-600-normal.woff2",
    "space-grotesk-latin-ext-600-normal.woff2",
]


def svg():
    for p in sorted((RADICE / "img").glob("*.svg")):
        s = p.read_text(encoding="utf-8")
        s = colore(s)
        p.write_text(s, encoding="utf-8")


def servizio():
    p = RADICE / "sw.js"
    righe = p.read_text(encoding="utf-8").split(NL)
    fuori = []
    inserito = False
    for riga in righe:
        if '"css/fonts/' in riga:
            if not inserito:
                fuori.extend('  "css/fonts/' + n + '",' for n in NUOVI_FONT)
                inserito = True
            continue
        fuori.append(riga)
    s = NL.join(fuori)
    s = s.replace("const VERSIONE = '1.0.1';", "const VERSIONE = '1.0.2';")
    p.write_text(s, encoding="utf-8")


def manifest():
    p = RADICE / "manifest.webmanifest"
    s = p.read_text(encoding="utf-8")
    s = colore(s)
    p.write_text(s, encoding="utf-8")


def font():
    cartella = RADICE / "css" / "fonts"
    cartella.mkdir(exist_ok=True)
    for vecchio in list(cartella.glob("fredoka-*")) + list(cartella.glob("nunito-*")):
        vecchio.unlink()
    base = "https://cdn.jsdelivr.net/fontsource/fonts/"
    for nome, sorgente in (
        ("inter-latin-400-normal.woff2", "inter@latest/latin-400-normal.woff2"),
        ("inter-latin-600-normal.woff2", "inter@latest/latin-600-normal.woff2"),
        ("inter-latin-700-normal.woff2", "inter@latest/latin-700-normal.woff2"),
        ("inter-latin-ext-400-normal.woff2", "inter@latest/latin-ext-400-normal.woff2"),
        ("inter-latin-ext-600-normal.woff2", "inter@latest/latin-ext-600-normal.woff2"),
        ("inter-latin-ext-700-normal.woff2", "inter@latest/latin-ext-700-normal.woff2"),
        ("space-grotesk-latin-600-normal.woff2", "space-grotesk@latest/latin-600-normal.woff2"),
        ("space-grotesk-latin-ext-600-normal.woff2", "space-grotesk@latest/latin-ext-600-normal.woff2"),
    ):
        destinazione = cartella / nome
        if destinazione.exists() and destinazione.stat().st_size > 1000:
            continue
        with urllib.request.urlopen(base + sorgente, timeout=60) as risposta:
            dati = risposta.read()
        if len(dati) < 1000:
            raise SystemExit("font vuoto: " + sorgente)
        destinazione.write_bytes(dati)


if __name__ == "__main__":
    css()
    html()
    svg()
    servizio()
    manifest()
    font()
    print("fatto")
