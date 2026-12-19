#!/usr/bin/env python3
"""
Generate Material Design 3 Expressive cards for Abudjagram Desktop.
"""

from __future__ import annotations

import base64
import html
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "readme"

# ---------------------------------------------------------------------------
# Color palettes
# ---------------------------------------------------------------------------
PALETTES = {
    "dark": {
        "hero_bg": "#271d1b",
        "card_bg": "#231917",
        "row_bg": "#322825",
        "chip_bg": "#3d322f",
        "primary": "#ffb59e",
        "on_primary": "#561f0e",
        "primary_container": "#723521",
        "on_primary_container": "#ffdbd0",
        "secondary_container": "#5d4037",
        "on_secondary_container": "#ffdbd0",
        "tertiary_container": "#52461a",
        "on_surface": "#f1dfda",
        "on_surface_variant": "#d8c2bc",
        "outline": "#53433f",
    },
    "light": {
        "hero_bg": "#fceae5",
        "card_bg": "#fff1ed",
        "row_bg": "#f7e4df",
        "chip_bg": "#f1dfda",
        "primary": "#8f4c36",
        "on_primary": "#ffffff",
        "primary_container": "#ffdbd0",
        "on_primary_container": "#723521",
        "secondary_container": "#ffdbd0",
        "on_secondary_container": "#5d4037",
        "tertiary_container": "#f5e2a7",
        "on_surface": "#231917",
        "on_surface_variant": "#53433f",
        "outline": "#d8c2bc",
    },
}

# ---------------------------------------------------------------------------
# Material Symbols (viewBox 0 -960 960 960) & 24x24 UI icons
# ---------------------------------------------------------------------------
ICONS_960 = {
    "download": "M480-320 280-520l56-58 104 104v-326h80v326l104-104 56 58-200 200ZM240-160q-33 0-56.5-23.5T160-240v-120h80v120h480v-120h80v120q0 33-23.5 56.5T720-160H240Z",
    "code": "M320-240 80-480l240-240 57 57-184 184 183 183-56 56Zm320 0-57-57 184-184-183-183 56-56 240 240-240 240Z",
    "palette": "M480-80q-82 0-155-31.5t-127.5-86Q143-252 111.5-325T80-480q0-84 32-157t87.5-127q55.5-54 130-85T489-880q79 0 150 26.5T763.5-780q53.5 47 85 111.5T880-527q0 108-63 170.5T650-294h-75q-18 0-31 14t-13 31q0 20 14.5 38t14.5 43q0 26-24.5 57T480-80ZM282-469q15-15 15-35t-15-35q-15-15-35-15t-35 15q-15 15-15 35t15 35q15 15 35 15t35-15Zm126-170q15-15 15-35t-15-35q-15-15-35-15t-35 15q-15 15-15 35t15 35q15 15 35 15t35-15Zm214 0q15-15 15-35t-15-35q-15-15-35-15t-35 15q-15 15-15 35t15 35q15 15 35 15t35-15Zm131 170q15-15 15-35t-15-35q-15-15-35-15t-35 15q-15 15-15 35t15 35q15 15 35 15t35-15Z",
    "heart": "M458-144q-11-4-19-12l-53-49Q262-320 171-424.5T80-643q0-90 60.5-150.5T290-854q51 0 101 24.5t89 80.5q44-56 91-80.5t99-24.5q89 0 149.5 60.5T880-643q0 114-91 218.5T574-205l-53 49q-8 8-19 12t-22 4q-11 0-22-4Z",
    "sparkle": "M480-80q0-83-31.5-156T363-363q-54-54-127-85.5T80-480q83 0 156-31.5T363-597q54-54 85.5-127T480-880q0 83 31.5 156T597-597q54 54 127 85.5T880-480q-83 0-156 31.5T597-363q-54 54-85.5 127T480-80Z",
    "chat": "M240-400h320v-80H240v80Zm0-120h480v-80H240v80Zm0-120h480v-80H240v80ZM80-80v-720q0-33 23.5-56.5T160-880h640q33 0 56.5 23.5T880-800v480q0 33-23.5 56.5T800-240H240L80-80Z",
    "media": "M160-160q-33 0-56.5-23.5T80-240v-480q0-33 23.5-56.5T160-800h640q33 0 56.5 23.5T880-720v480q0 33-23.5 56.5T800-160H160Zm40-120h560L575-520 450-355l-90-120-160 195Zm120-300q25 0 42.5-17.5T380-640q0-25-17.5-42.5T320-700q-25 0-42.5 17.5T260-640q0 25 17.5 42.5T320-580Z",
    "shield": "M480-80q-139-35-229.5-159.5T160-516v-244l320-120 320 120v244q0 152-90.5 276.5T480-80Zm-42-260 226-226-56-58-170 170-84-84-56 56 140 142Z",
    "bell": "M160-200v-80h80v-280q0-83 50-147.5T420-792v-28q0-25 17.5-42.5T480-880q25 0 42.5 17.5T540-820v28q80 20 130 84.5T720-560v280h80v80H160ZM480-80q-33 0-56.5-23.5T400-160h160q0 33-23.5 56.5T480-80Z",
    "extension": "M380-120H200q-33 0-56.5-23.5T120-200v-180q45-4 77.5-35.5T230-490q0-43-32.5-74.5T120-600v-180q0-33 23.5-56.5T200-860h160q4-42 35-71t75-29q44 0 75 29t35 71h160q33 0 56.5 23.5T820-780v160q42 4 71 35t29 75q0 44-29 75t-71 35v160q0 33-23.5 56.5T740-120H560q-4-45-35.5-77.5T450-230q-43 0-74.5 32.5T340-120h40Z",
    "bolt": "m422-232 207-248H469l29-227-185 267h139l-30 208ZM320-80l40-280H160l360-520h80l-40 320h240L400-80h-80Z",
    "desktop": "M160-160q-33 0-56.5-23.5T80-240v-480q0-33 23.5-56.5T160-800h640q33 0 56.5 23.5T880-720v480q0 33-23.5 56.5T800-160H160Zm0-80h640v-480H160v480Zm160 160v-40h320v40H320Z",
    "terminal": "M160-160q-33 0-56.5-23.5T80-240v-480q0-33 23.5-56.5T160-800h640q33 0 56.5 23.5T880-720v480q0 33-23.5 56.5T800-160H160Zm0-80h640v-400H160v400Zm140-40-56-56 103-104-104-104 57-56 160 160-160 160Zm180 0v-80h240v80H480Z",
    "globe": "M323-111.5Q250-143 196-197t-85-127.5Q80-398 80-482t31-156.5Q142-711 196-765t127-84.5Q396-880 480-880t157 30.5Q710-819 764-765t85 126.5Q880-566 880-482t-31 157.5Q818-251 764-197t-127 85.5Q564-80 480-80t-157-31.5ZM480-138q35-36 58.5-82.5T577-331H384q14 60 37.5 108t58.5 85Zm-85-12q-25-38-43-82t-30-99H172q38 71 88 111.5T395-150Zm171-1q72-23 129.5-69T788-331H639q-13 54-30.5 98T566-151ZM152-391h159q-3-27-3.5-48.5T307-482q0-25 1-44.5t4-43.5H152q-7 24-9.5 43t-2.5 45q0 26 2.5 46.5T152-391Zm221 0h215q4-31 5-50.5t1-40.5q0-20-1-38.5t-5-49.5H373q-4 31-5 49.5t-1 38.5q0 21 1 40.5t5 50.5Zm275 0h160q7-24 9.5-44.5T820-482q0-26-2.5-45t-9.5-43H649q3 35 4 53.5t1 34.5q0 22-1.5 41.5T648-391Zm-10-239h150q-33-69-90.5-115T565-810q25 37 42.5 80T638-630Zm-254 0h194q-11-53-37-102.5T480-820q-32 27-54 71t-42 119Zm-212 0h151q11-54 28-96.5t43-82.5q-75 19-131 64t-91 115Z",
    "arrow_ne": "M654-658 263-267q-9 9-21 9t-21-9q-9-9-9-21t9-21l391-391H264q-12.75 0-21.37-8.68-8.63-8.67-8.63-21.5 0-12.82 8.63-21.32 8.62-8.5 21.37-8.5h420q12.75 0 21.38 8.62Q714-742.75 714-730v420q0 12.75-8.68 21.37-8.67 8.63-21.5 8.63-12.82 0-21.32-8.63-8.5-8.62-8.5-21.37v-348Z",
    "fork": "M680-160q-50 0-85-35t-35-85q0-39 22.5-69.5T640-392v-88q0-33-23.5-56.5T560-560H400q-33 0-56.5 23.5T320-480v88q35 12 57.5 42.5T400-280q0 50-35 85t-85 35q-50 0-85-35t-35-85q0-39 22.5-69.5T240-392v-176q-35-12-57.5-42.5T160-680q0-50 35-85t85-35q50 0 85 35t35 85q0 39-22.5 69.5T320-568v40q19-16 42.5-24t49.5-8h148q66 0 113 47t47 113v8q35 12 57.5 42.5T800-280q0 50-35 85t-85 35Z",
    "star": "M480-269 294-157q-8 5-17 4.5t-16-5.5q-7-5-10.5-13t-1.5-18l49-212-164-143q-8-7-9.5-15.5t.5-16.5q2-8 9-13.5t17-6.5l217-19 84-200q4-9 12-13.5t16-4.5q8 0 16 4.5t12 13.5l84 200 217 19q10 1 17 6.5t9 13.5q2 8 .5 16.5T826-544L662-401l49 212q2 10-1.5 18T699-158q-7 5-16 5.5t-17-4.5L480-269Z",
    "send": "M120-160v-640l760 320-760 320Zm80-120 474-200-474-200v140l240 60-240 60v140Z",
    "proxy": "M480-80q-83 0-156-31.5T197-197q-54-54-85.5-127T80-480q0-83 31.5-156T197-763q54-54 127-85.5T480-880q83 0 156 31.5T763-763q54 54 85.5 127T880-480q0 83-31.5 156T763-197q-54 54-127 85.5T480-80Zm-40-160h80v-200h200v-80H520v-200h-80v200H240v80h200v200Z",
    "lock": "M240-80q-33 0-56.5-23.5T160-160v-400q0-33 23.5-56.5T240-640h40v-80q0-83 58.5-141.5T480-920q83 0 141.5 58.5T680-720v80h40q33 0 56.5 23.5T800-560v400q0 33-23.5 56.5T720-80H240Zm240-200q33 0 56.5-23.5T560-360q0-33-23.5-56.5T480-440q-33 0-56.5 23.5T400-360q0 33 23.5 56.5T480-280ZM360-640h240v-80q0-50-35-85t-85-35q-50 0-85 35t-35 85v80Z",
    "balance": "M160-120v-80h280v-520q-27-9-43.5-32.5T380-804l-148 36 88 228q0 50-35 85t-85 35q-50 0-85-35t-35-85l88-228-48 12v-82l262-64q12-23 34.5-36.5T480-940q29 0 51.5 13.5T566-890l262 64v82l-48-12 88 228q0 50-35 85t-85 35q-50 0-85-35t-35-85l88-228-148-36q0 28-16.5 51.5T520-720v520h280v80H160Z",
    "person": "M372-523q-42-42-42-108t42-108q42-42 108-42t108 42q42 42 42 108t-42 108q-42 42-108 42t-108-42ZM160-220v-34q0-38 19-65t49-41q67-30 128.5-45T480-420q62 0 123 15.5T731-360q31 14 50 41t19 65v34q0 25-17.5 42.5T740-160H220q-25 0-42.5-17.5T160-220Z",
    "archive": "M200-120q-33 0-56.5-23.5T120-200v-499q-18-11-29-29.5T80-770v-50q0-33 23.5-56.5T160-900h640q33 0 56.5 23.5T880-820v50q0 23-11 41.5T840-699v499q0 33-23.5 56.5T760-120H200Zm0-560v480h560v-480H200Zm-40-80h640v-60H160v60Zm200 280h240v-80H360v80Z",
    "help": "M478-240q21 0 35.5-14.5T528-290q0-21-14.5-35.5T478-340q-21 0-35.5 14.5T428-290q0 21 14.5 35.5T478-240Zm-36-154h74q0-33 7.5-52t42.5-52q26-26 41-49.5t15-56.5q0-56-41-86t-97-30q-57 0-92.5 30T342-618l66 26q5-18 22.5-39t53.5-21q32 0 48 17.5t16 38.5q0 20-12 37.5T506-526q-44 39-54 59t-10 73Zm38 314q-83 0-156-31.5T197-197q-54-54-85.5-127T80-480q0-83 31.5-156T197-763q54-54 127-85.5T480-880q83 0 156 31.5T763-763q54 54 85.5 127T880-480q0 83-31.5 156T763-197q-54 54-127 85.5T480-80Z",
    "bug": "M480-120q-64 0-114.5-33T283-240l-95 54-40-69 103-60q-3-11-5-22.5t-4-22.5H120v-80h122q2-12 4-23.5t5-22.5l-103-60 40-69 94 55q8-14 18.5-27.5T322-612q-2-7-2-14v-14q0-24 7-46t19-41l-66-66 56-57 70 68q17-9 35.5-13.5T480-800q20 0 39 5t36 14l69-69 56 57-66 66q12 19 18.5 41t6.5 46v13.5q0 6.5-2 13.5 11 11 21.5 25t18.5 28l95-54 40 69-104 59q3 11 5.5 22.5T718-440h122v80H718q-2 12-4 23.5t-5 22.5l103 60-40 69-95-55q-32 54-82.5 87T480-120Zm-80-240h160v-80H400v80Zm0-160h160v-80H400v80Z",
    "forum": "M280-240q-17 0-28.5-11.5T240-280v-80h520v-360h80q17 0 28.5 11.5T880-680v600L720-240H280ZM80-280v-560q0-17 11.5-28.5T120-880h520q17 0 28.5 11.5T680-840v360q0 17-11.5 28.5T640-440H240L80-280Z",
}

ICONS_24 = {
    "telegram": "M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z",
}

# ---------------------------------------------------------------------------
# Helpers: organic MD3E shapes, fonts, styles, text width estimation
# ---------------------------------------------------------------------------
def load_logo():
    logo = ROOT / "abudjagram" / "branding" / "app-girl-a.png"
    return base64.b64encode(logo.read_bytes()).decode("ascii")

CSS_ANIM = """.up{animation:up .8s cubic-bezier(.05,.7,.1,1) both}
.pop{transform-box:fill-box;transform-origin:center;animation:pop .6s cubic-bezier(.34,1.56,.64,1) both}
.fade{animation:fade .9s ease both}
.spin{transform-box:fill-box;transform-origin:center;animation:spin 40s linear infinite}
.spin-r{transform-box:fill-box;transform-origin:center;animation:spin 28s linear infinite reverse}
.bob{transform-box:fill-box;transform-origin:center;animation:bob 7s ease-in-out infinite}
.wght{animation:wght 1.6s cubic-bezier(.2,0,0,1) .2s both}
.wave{animation:wave 2.4s linear infinite}
@keyframes up{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:scale(1)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes bob{0%,100%{transform:translateY(0) rotate(0)}50%{transform:translateY(-10px) rotate(12deg)}}
@keyframes wght{from{font-variation-settings:'ROND' 100,'wght' 400}to{font-variation-settings:'ROND' 100,'wght' 760}}
@keyframes wave{from{transform:translateX(0)}to{transform:translateX(-48px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}"""


def build_style(g_b64: str, r_b64: str | None = None, include_font: bool = True) -> str:
    return (
        "<style>text{font-family:'Segoe UI',Arial,sans-serif;}"
        + CSS_ANIM + "</style>"
    )

def scallop_path(cx: float, cy: float, r_base: float, r_amp: float, petals: int, phase: float = 0.0, steps: int = 160) -> str:
    pts = []
    for i in range(steps):
        a = (2 * math.pi * i) / steps
        r = r_base + r_amp * math.cos(petals * a + phase)
        x = cx + r * math.cos(a)
        y = cy + r * math.sin(a)
        pts.append(f"{'M' if i == 0 else 'L'}{x:.1f} {y:.1f}")
    return " ".join(pts) + " Z"


def icon_960(name: str, cx: float, cy: float, size: float, fill: str) -> str:
    if name in ICONS_24:
        d = ICONS_24[name]
        scale = size / 24.0
        tx = cx - size / 2.0
        ty = cy - size / 2.0
        return f'<path d="{d}" fill="{fill}" transform="translate({tx:.1f} {ty:.1f}) scale({scale:.4f})"/>'
    d = ICONS_960[name]
    scale = size / 960.0
    tx = cx - size / 2.0
    ty = cy + size / 2.0
    return f'<path d="{d}" fill="{fill}" transform="translate({tx:.1f} {ty:.1f}) scale({scale:.4f})"/>'


def est_text_w(text: str, size: float, weight: int = 500) -> float:
    narrow = set("ilI1|!.,:;'`· ")
    wide = set("mwMWЖШЩЮФжшщюф@")
    w = 0.0
    factor = 1.04 if weight >= 600 else 1.0
    for ch in text:
        if ch in narrow:
            w += 0.34
        elif ch in wide:
            w += 0.84
        elif ch.isupper():
            w += 0.67
        elif ch.isdigit():
            w += 0.58
        else:
            w += 0.55
    return w * size * factor


def svg_wrap(w: float, h: float, title: str, style: str, body: str) -> str:
    t = html.escape(title)
    ws = f"{w:.2f}".rstrip("0").rstrip(".")
    hs = f"{h:.2f}".rstrip("0").rstrip(".")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{ws}" height="{hs}" viewBox="0 0 {ws} {hs}" role="img" aria-label="{t}">'
        f"<title>{t}</title>{style}{body}</svg>"
    )


# ---------------------------------------------------------------------------
# 1. Hero Card (840 x 300)
# ---------------------------------------------------------------------------
def make_hero(lang: str, mode: str, g_b64: str, r_b64: str, logo_b64: str) -> str:
    p = PALETTES[mode]
    style = build_style(g_b64, r_b64 if lang == "ru" else None)

    eyebrow = "0.1 Beta · GPL-3.0"
    tagline = (
        "Нативный клиент Telegram для Windows."
        if lang == "ru"
        else "Native Telegram client for Windows."
    )
    chips = (
        [("desktop", "Windows 10 / 11 x64"), ("code", "C++ · Qt 6")]
        if lang == "ru"
        else [("desktop", "Windows 10 / 11 x64"), ("code", "C++ · Qt 6")]
    )

    # Decorative background shapes with organic shapes
    big_star = scallop_path(780, 30, 120, 30, 8, phase=-math.pi / 2, steps=180)
    clover = scallop_path(690, 292, 48, 14, 4, phase=-math.pi / 2, steps=140)
    gear = scallop_path(812, 236, 31, 3.2, 10, phase=0.0, steps=140)

    # Scalloped avatar frame on left (cx=150, cy=150)
    halo = scallop_path(150, 150, 104, 8.5, 10, phase=0.0, steps=180)
    cutout = scallop_path(150, 150, 96, 6.0, 8, phase=-math.pi / 2, steps=180)
    ava_clip = scallop_path(150, 150, 92, 5.8, 8, phase=-math.pi / 2, steps=180)

    # Chips row
    cx = 294.0
    chips_svg = []
    for idx, (ico, label) in enumerate(chips):
        tw = est_text_w(label, 14.5, 500)
        pw = max(92.0, 44.0 + tw + 18.0)
        chips_svg.append(
            f'<g class="pop" style="animation-delay:{0.55 + idx * 0.1:.2f}s">'
            f'<rect x="{cx:.1f}" y="234" width="{pw:.1f}" height="36" rx="10" fill="{p["secondary_container"]}"/>'
            f'{icon_960(ico, cx + 22.0, 252.0, 18.0, p["primary"])}'
            f'<text x="{cx + 39.0:.1f}" y="257.2" fill="{p["on_secondary_container"]}" '
            f'style="font-size:14.5px;font-weight:500;">{html.escape(label)}</text></g>'
        )
        cx += pw + 10.0

    body = (
        f'<clipPath id="card"><rect width="840" height="300" rx="32"/></clipPath>'
        f'<rect width="840" height="300" rx="32" fill="{p["hero_bg"]}"/>'
        f'<g clip-path="url(#card)">'
        f'<path class="spin" d="{big_star}" fill="{p["primary_container"]}"/>'
        f'<path class="bob" d="{clover}" fill="{p["tertiary_container"]}"/>'
        f'<path class="spin-r" d="{gear}" fill="{p["secondary_container"]}"/>'
        f"</g>"
        f'<path class="spin" d="{halo}" fill="{p["primary"]}" opacity=".9"/>'
        f'<clipPath id="ava"><path d="{ava_clip}"/></clipPath>'
        f'<path d="{cutout}" fill="{p["hero_bg"]}"/>'
        f'<g class="fade" clip-path="url(#ava)">'
        f'<rect x="50" y="50" width="200" height="200" fill="#ad9a9e"/>'
        f'<image href="data:image/png;base64,{logo_b64}" x="50" y="50" width="200" height="200" preserveAspectRatio="xMidYMid slice"/>'
        f"</g>"
        f'<text x="294" y="88" fill="{p["on_surface_variant"]}" style="font-size:20px;font-weight:500;animation-delay:0.10s;" class="up">{html.escape(eyebrow)}</text>'
        f'<g class="up" style="animation-delay:0.20s"><text x="291" y="156" fill="{p["on_surface"]}" style="font-size:42px;font-weight:760;" class="wght">Abudjagram Desktop</text></g>'
        f'<text class="up" x="294" y="196" fill="{p["on_surface_variant"]}" style="font-size:18.5px;font-weight:400;">{html.escape(tagline)}</text>'
        + "".join(chips_svg)
    )
    return svg_wrap(840, 300, "Abudjagram Desktop", style, body)


# ---------------------------------------------------------------------------
# 2. Clickable Navigation Pill Bar (sliced to 840 x 88, 100% seamless)
# ---------------------------------------------------------------------------
def make_action_bar(lang: str, mode: str, g_b64: str, r_b64: str) -> tuple[dict[str, str], list[tuple[str, float]]]:
    p = PALETTES[mode]
    items = (
        [
            ("download", "Релизы"),
            ("code", "Исходники" if lang == "ru" else "Source"),
            ("balance", "GPL-3.0"),
            ("globe", "English"),
        ]
        if lang == "ru"
        else [
            ("download", "Releases"),
            ("code", "Исходники" if lang == "ru" else "Source"),
            ("balance", "GPL-3.0"),
            ("globe", "Русский"),
        ]
    )

    widths = []
    for ico, label in items:
        tw = est_text_w(label, 15.5, 600)
        pill_w = max(116.0, 46.0 + tw + 22.0)
        widths.append(round(pill_w + 10.0, 2))

    total_mid = sum(widths)
    cap_w = round((840.0 - total_mid) / 2.0, 2)

    svgs: dict[str, str] = {}
    meta: list[tuple[str, float]] = []

    no_font_style = build_style(g_b64, None, include_font=False)
    svgs[f"bar-{lang}-l-{mode}.svg"] = svg_wrap(
        cap_w, 88, "", no_font_style, f'<rect width="{cap_w + 40:.1f}" height="88" rx="32" fill="{p["card_bg"]}"/>'
    )
    meta.append((f"bar-{lang}-l", cap_w / 840.0 * 100.0))

    for idx, ((ico, label), slice_w) in enumerate(zip(items, widths), start=1):
        has_cyr = any("\u0400" <= c <= "\u04ff" for c in label)
        st = build_style(g_b64, r_b64 if has_cyr else None, include_font=True)
        pill_w = slice_w - 10.0
        tw = est_text_w(label, 15.5, 600)
        content_w = 21.0 + 8.0 + tw
        start_x = max(18.0, (pill_w - content_w) / 2.0)
        body = (
            f'<rect x="-1" width="{slice_w + 2:.1f}" height="88" fill="{p["card_bg"]}"/>'
            f'<g transform="translate(5 21)"><g class="pop" style="animation-delay:{(idx - 1) * 0.08:.2f}s">'
            f'<rect width="{pill_w:.1f}" height="46" rx="23" fill="{p["secondary_container"]}"/>'
            f'{icon_960(ico, start_x + 10.5, 23.0, 20.5, p["on_secondary_container"])}'
            f'<text x="{start_x + 29.0:.1f}" y="28.6" fill="{p["on_secondary_container"]}" style="font-size:15.5px;font-weight:600;">{html.escape(label)}</text>'
            f"</g></g>"
        )
        svgs[f"bar-{lang}-{idx}-{mode}.svg"] = svg_wrap(slice_w, 88, label, st, body)
        meta.append((f"bar-{lang}-{idx}", slice_w / 840.0 * 100.0))

    svgs[f"bar-{lang}-r-{mode}.svg"] = svg_wrap(
        cap_w, 88, "", no_font_style, f'<rect x="-40" width="{cap_w + 40:.1f}" height="88" rx="32" fill="{p["card_bg"]}"/>'
    )
    meta.append((f"bar-{lang}-r", cap_w / 840.0 * 100.0))

    return svgs, meta


# ---------------------------------------------------------------------------
# 2.5. Community & Feedback Pill Bar (sliced to 840 x 88, 100% seamless)
# ---------------------------------------------------------------------------
def make_about(lang: str, mode: str, g_b64: str, r_b64: str) -> str:
    p = PALETTES[mode]
    style = build_style(g_b64, r_b64 if lang == "ru" else None)

    title = "Главное в Abudjagram" if lang == "ru" else "Highlights"
    rows = (
        [
            ("palette", "Liquid Glass и MD3 Expressive, настройка внешнего вида"),
            ("sparkle", "Фирменные иконки и мастер первоначальной настройки"),
            ("shield", "Отдельный профиль, локальные пресеты и открытый код"),
        ]
        if lang == "ru" else [
            ("palette", "Liquid Glass and MD3 Expressive, custom appearance"),
            ("sparkle", "Original icons and initial setup wizard"),
            ("shield", "Separate profile, local presets and open source"),
        ]
    )

    badge = scallop_path(48, 45.5, 18.6, 1.5, 9, phase=-math.pi / 2, steps=120)
    parts = [
        f'<rect width="840" height="254" rx="32" fill="{p["card_bg"]}"/>',
        f'<path class="pop" style="animation-delay:0.00s" d="{badge}" fill="{p["primary_container"]}"/>',
        f'<g class="pop" style="animation-delay:0.05s">{icon_960("sparkle", 48.0, 45.5, 22.0, p["on_primary_container"])}</g>',
        f'<text x="82" y="53.5" fill="{p["on_surface"]}" style="font-size:24px;font-weight:600;" class="up">{html.escape(title)}</text>',
    ]

    for idx, (ico, text) in enumerate(rows):
        ry = 86 + idx * 54
        parts.append(
            f'<g class="up" style="animation-delay:{0.12 + idx * 0.1:.2f}s">'
            f'<rect x="28" y="{ry}" width="784" height="46" rx="16" fill="{p["row_bg"]}"/>'
            f'<circle cx="54" cy="{ry + 23}" r="15" fill="{p["secondary_container"]}"/>'
            f'{icon_960(ico, 54.0, ry + 23.0, 18.0, p["on_secondary_container"])}'
            f'<text x="82" y="{ry + 28.8:.1f}" fill="{p["on_surface"]}" style="font-size:16.5px;font-weight:500;">{html.escape(text)}</text>'
            f"</g>"
        )

    return svg_wrap(840, 254, title, style, "".join(parts))


# ---------------------------------------------------------------------------
# 4. Feature Half-Width Cards (412 x 264, 2x3 grid)
# ---------------------------------------------------------------------------
FEATURES = {
    "ru": [
        ("palette", "Оформление", "MD3E & Glass", ["Четыре режима интерфейса", "Акцент и настройка списка чатов", "Анимации и фирменные иконки", "Гибкие параметры внешнего вида"]),
        ("chat", "Сообщения", "Messaging", ["Чаты, группы и каналы", "Ответы и пересылка сообщений", "Настройки перевода", "Панель быстрого доступа"]),
        ("media", "Ввод и медиа", "Media", ["Фото, видео и документы", "Стикеры и эмодзи", "Настройки отображения медиа", "Управление воспроизведением"]),
        ("shield", "Приватность", "Profile", ["Собственный профиль клиента", "Параметры отображения номера", "Настройки приватности", "Локальные настройки"]),
        ("bell", "Уведомления", "Windows", ["Настройки системного трея", "Фирменный значок Windows", "Звуки и уведомления", "Ручное обновление клиента"]),
        ("code", "Открытый код", "GPL-3.0", ["Нативный C++ и Qt 6", "Локальные пресеты", "История изменений на GitHub", "Разработка версии 0.1 Beta"]),
    ],
    "en": [
        ("palette", "Appearance", "MD3E & Glass", ["Four interface styles", "Accent and chat list settings", "Animations and original icons", "Flexible appearance options"]),
        ("chat", "Messages", "Messaging", ["Chats, groups and channels", "Replies and message forwarding", "Translation settings", "Quick access bar"]),
        ("media", "Input & media", "Media", ["Photos, videos and documents", "Stickers and emoji", "Media display settings", "Playback controls"]),
        ("shield", "Privacy", "Profile", ["Separate client profile", "Phone number display settings", "Privacy options", "Local settings"]),
        ("bell", "Notifications", "Windows", ["System tray settings", "Original Windows icon", "Sound and notifications", "Manual client updates"]),
        ("code", "Open source", "GPL-3.0", ["Native C++ and Qt 6", "Local presets", "Change history on GitHub", "0.1 Beta development"]),
    ],
}

def make_feature_card(idx: int, lang: str, mode: str, g_b64: str, r_b64: str) -> str:
    p = PALETTES[mode]
    ico, title, tag, bullets = FEATURES[lang][idx]
    style = build_style(g_b64, r_b64 if lang == "ru" else None)

    petals = 4 if idx % 2 == 0 else 8
    amp = 4.2 if petals == 4 else 2.4
    badge = scallop_path(50, 50, 26.5, amp, petals, phase=-math.pi / 2, steps=120)

    tag_w = max(68.0, est_text_w(tag, 12.5, 500) + 24.0)
    tag_x = 388.0 - tag_w

    bullet_svg = []
    for b_idx, line in enumerate(bullets):
        by = 144 + b_idx * 27
        bullet_svg.append(
            f'<g class="up" style="animation-delay:{0.18 + b_idx * 0.06:.2f}s">'
            f'<circle cx="30" cy="{by - 4.5:.1f}" r="3.2" fill="{p["primary"]}"/>'
            f'<text x="42" y="{by}" fill="{p["on_surface_variant"]}" style="font-size:14.2px;font-weight:450;">{html.escape(line)}</text>'
            f"</g>"
        )

    body = (
        f'<rect width="412" height="260" rx="32" fill="{p["card_bg"]}"/>'
        f'<g class="pop" style="animation-delay:0.05s"><path d="{badge}" fill="{p["primary_container"]}"/></g>'
        f'<g class="pop" style="animation-delay:0.12s">{icon_960(ico, 50.0, 50.0, 26.0, p["on_primary_container"])}</g>'
        f'<g class="pop" style="animation-delay:0.16s">'
        f'<rect x="{tag_x:.1f}" y="34" width="{tag_w:.1f}" height="28" rx="10" fill="{p["secondary_container"]}"/>'
        f'<text x="{tag_x + tag_w / 2:.1f}" y="52.3" fill="{p["on_secondary_container"]}" text-anchor="middle" style="font-size:12.5px;font-weight:500;">{html.escape(tag)}</text>'
        f"</g>"
        f'<text x="24" y="114" fill="{p["on_surface"]}" style="font-size:22px;font-weight:650;animation-delay:0.12s;" class="up">{html.escape(title)}</text>'
        + "".join(bullet_svg)
    )
    return svg_wrap(412, 260, title, style, body)


# ---------------------------------------------------------------------------
# 5. Animated Wave Divider (840 x 28)
# ---------------------------------------------------------------------------
def make_wave(mode: str, g_b64: str) -> str:
    p = PALETTES[mode]
    style = build_style(g_b64, None, include_font=False)
    pts = []
    for x in range(0, 940, 4):
        y = 14.0 + 5.0 * math.sin(2 * math.pi * x / 48.0)
        pts.append(f"{'M' if x == 0 else 'L'}{x} {y:.1f}")
    d = " ".join(pts)
    body = (
        f'<clipPath id="w"><rect width="840" height="28"/></clipPath>'
        f'<g clip-path="url(#w)">'
        f'<path class="wave" d="{d}" fill="none" stroke="{p["primary"]}" stroke-width="5" stroke-linecap="round"/>'
        f"</g>"
    )
    return svg_wrap(840, 28, "divider", style, body)


# ---------------------------------------------------------------------------
# 6. Install Card (840 x 254)
# ---------------------------------------------------------------------------
def make_install(lang: str, mode: str, g_b64: str, r_b64: str) -> str:
    p = PALETTES[mode]
    style = build_style(g_b64, r_b64 if lang == "ru" else None)

    title = "Установка Abudjagram" if lang == "ru" else "Install Abudjagram"
    rows = (
        [
            ("desktop", "Windows x64", "Windows 10 и 11 — цель проекта"),
            ("archive", "Portable ZIP", "Распакуйте архив в отдельную папку"),
            ("code", "Исходники", "Сборка доступна из открытого репозитория"),
        ]
        if lang == "ru" else [
            ("desktop", "Windows x64", "Windows 10 and 11 are the target platforms"),
            ("archive", "Portable ZIP", "Extract the archive into a separate folder"),
            ("code", "Source", "Build from the open repository"),
        ]
    )

    badge = scallop_path(48, 45.5, 18.6, 1.5, 9, phase=-math.pi / 2, steps=120)
    parts = [
        f'<rect width="840" height="254" rx="32" fill="{p["card_bg"]}"/>',
        f'<path class="pop" d="{badge}" fill="{p["primary_container"]}"/>',
        f'<g class="pop" style="animation-delay:0.05s">{icon_960("download", 48.0, 45.5, 22.0, p["on_primary_container"])}</g>',
        f'<text x="82" y="53.5" fill="{p["on_surface"]}" style="font-size:24px;font-weight:600;" class="up">{html.escape(title)}</text>',
    ]

    for idx, (ico, plat, desc) in enumerate(rows):
        ry = 86 + idx * 54
        plat_w = max(116.0, est_text_w(plat, 13.0, 600) + 22.0)
        parts.append(
            f'<g class="up" style="animation-delay:{0.12 + idx * 0.09:.2f}s">'
            f'<rect x="28" y="{ry}" width="784" height="46" rx="16" fill="{p["row_bg"]}"/>'
            f'<circle cx="54" cy="{ry + 23}" r="15" fill="{p["secondary_container"]}"/>'
            f'{icon_960(ico, 54.0, ry + 23.0, 18.0, p["on_secondary_container"])}'
            f'<rect x="78" y="{ry + 10}" width="{plat_w:.1f}" height="26" rx="9" fill="{p["chip_bg"]}"/>'
            f'<text x="{78 + plat_w / 2:.1f}" y="{ry + 27.6:.1f}" fill="{p["primary"]}" text-anchor="middle" style="font-size:13px;font-weight:600;">{html.escape(plat)}</text>'
            f'<text x="{88 + plat_w:.1f}" y="{ry + 28.4:.1f}" fill="{p["on_surface_variant"]}" style="font-size:14px;font-weight:450;">{html.escape(desc)}</text>'
            f"</g>"
        )

    return svg_wrap(840, 254, title, style, "".join(parts))


# ---------------------------------------------------------------------------
# 7. Section Header Cards (840 x 84)
# ---------------------------------------------------------------------------
def make_section_header(ico: str, title: str, subtitle: str, lang: str, mode: str, g_b64: str, r_b64: str) -> str:
    p = PALETTES[mode]
    style = build_style(g_b64, r_b64 if lang == "ru" else None)
    badge = scallop_path(48, 42, 18.6, 1.5, 9, phase=-math.pi / 2, steps=120)
    sub_w = est_text_w(subtitle, 13.0, 500) + 26.0
    sub_x = 812.0 - sub_w
    body = (
        f'<rect width="840" height="84" rx="28" fill="{p["card_bg"]}"/>'
        f'<path class="pop" d="{badge}" fill="{p["primary_container"]}"/>'
        f'<g class="pop" style="animation-delay:0.05s">{icon_960(ico, 48.0, 42.0, 21.0, p["on_primary_container"])}</g>'
        f'<text x="82" y="50" fill="{p["on_surface"]}" style="font-size:23px;font-weight:600;" class="up">{html.escape(title)}</text>'
        f'<g class="pop" style="animation-delay:0.12s">'
        f'<rect x="{sub_x:.1f}" y="27" width="{sub_w:.1f}" height="30" rx="11" fill="{p["secondary_container"]}"/>'
        f'<text x="{sub_x + sub_w / 2:.1f}" y="46.5" fill="{p["on_secondary_container"]}" text-anchor="middle" style="font-size:13px;font-weight:500;">{html.escape(subtitle)}</text>'
        f"</g>"
    )
    return svg_wrap(840, 84, title, style, body)


# ---------------------------------------------------------------------------
# 8. Clickable Credit Mini-Cards (412 x 148, 2x3 grid)
# ---------------------------------------------------------------------------
def make_pill_button(ico: str, label: str, primary: bool, mode: str, g_b64: str, r_b64: str) -> str:
    p = PALETTES[mode]
    has_cyr = any("\u0400" <= c <= "\u04ff" for c in label)
    style = build_style(g_b64, r_b64 if has_cyr else None)
    tw = est_text_w(label, 16.5, 600)
    content_w = 22.0 + 10.0 + tw
    w = round(max(154.0, content_w + 56.0), 1)
    start_x = (w - content_w) / 2.0
    bg = p["primary"] if primary else p["secondary_container"]
    fg = p["on_primary"] if primary else p["on_secondary_container"]
    body = (
        f'<g class="pop">'
        f'<rect width="{w:.1f}" height="56" rx="28" fill="{bg}"/>'
        f'{icon_960(ico, start_x + 11.0, 28.0, 22.0, fg)}'
        f'<text x="{start_x + 32.0:.1f}" y="34.0" fill="{fg}" style="font-size:16.5px;font-weight:600;">{html.escape(label)}</text>'
        f"</g>"
    )
    return svg_wrap(w, 56, label, style, body)


# ---------------------------------------------------------------------------
# Main generator
# ---------------------------------------------------------------------------
def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    logo_b64 = load_logo()
    g_b64 = r_b64 = ""
    for mode in ("dark", "light"):
        for lang in ("ru", "en"):
            def save(name, value):
                (OUT / f"{name}-{lang}-{mode}.svg").write_text(value, encoding="utf-8")

            save("hero", make_hero(lang, mode, g_b64, r_b64, logo_b64))
            bar_svgs, _ = make_action_bar(lang, mode, g_b64, r_b64)
            for name, value in bar_svgs.items():
                (OUT / name).write_text(value, encoding="utf-8")
            save("about", make_about(lang, mode, g_b64, r_b64))
            for i in range(len(FEATURES[lang])):
                save(f"feat-{i + 1}", make_feature_card(i, lang, mode, g_b64, r_b64))
            save("install", make_install(lang, mode, g_b64, r_b64))
            save("btn-download", make_pill_button(
                "download", "Релизы Windows" if lang == "ru" else "Windows releases", True, mode, g_b64, r_b64))
            save("hdr-build", make_section_header(
                "terminal", "Сборка из исходников" if lang == "ru" else "Build from source",
                "C++ · Qt 6", lang, mode, g_b64, r_b64))
            save("hdr-faq", make_section_header(
                "help", "Частые вопросы" if lang == "ru" else "FAQ",
                "0.1 Beta", lang, mode, g_b64, r_b64))
        (OUT / f"wave-{mode}.svg").write_text(make_wave(mode, g_b64), encoding="utf-8")

if __name__ == "__main__":
    main()
