import os

# Lock-the-character AI video formula, 1000 chars max.
# Dense numbered steps: reference sheet, identity
# anchors pasted verbatim into every shot, seed and
# reference-image continuity, one voice profile,
# lip-sync and QC defaults, then troubleshooting.
# Original character: Pip, a lighthouse keeper's cat.
# Revision: hex palette anchors the scarf colour.
LINE = (
    "1) SHEET: generate Pip (orange tabby, teal scarf, brass bell, "
    "green eyes, round belly) front/side/back + 6 expressions; save as REF. "
    "2) ANCHOR (paste verbatim every shot): 'Pip, orange tabby, teal scarf, "
    "brass bell, green eyes, 2D storybook, warm palette #F2A65A/#2A7F7F'. "
    "3) SHOT TEMPLATE: '[ANCHOR], [action], [expression], [shot size], "
    "[camera move], [location+light], negative: extra limbs, outfit change, "
    "new character, text'. 4) CONTINUITY: same seed family, REF as image "
    "reference every scene, LoRA/adapter if supported, wardrobe/props list "
    "checked per shot, match cut on bell jingle. 5) VOICE: one TTS profile "
    "(young, bright, 0.95x), same settings all lines; lip-sync to final "
    "audio, ambience -18dB under dialogue, music ducked -6dB. "
    "6) QC: upscale 2x, 24fps, fix flicker with frame interpolation, "
    "export H.264 CRF18. 7) FIX: face drift->raise REF weight; scarf "
    "colour shift->restate hex; voice change->re-render line, never patch."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
