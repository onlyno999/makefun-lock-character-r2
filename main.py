import os

# Revised: anchors, continuity, sound, QC and troubleshooting in one dense formula.
text = (
    "FORMULA: 1) REFERENCE SHEET: front/side/back + 4 expressions, one original character; anchors: face, hair, outfit, "
    "palette (3 hex), proportions, signature prop. 2) SHOT PROMPT = [same anchors, never redesign/age/swap clothes] + "
    "[one action] + [one camera move] + [same style, palette, lighting] + [negative: no morphing, extra fingers, text, new characters]. "
    "3) CONTINUITY: same seed/reference (or LoRA) every shot; change only action, background, camera; wardrobe/prop identical; "
    "cut on movement, keep screen direction. 4) SOUND: one voice profile (age, accent, pace); dialogue first, lip-sync to it; "
    "room tone under scenes, music only where named, SFX matched to actions. 5) QC: freeze-frame vs sheet each shot; re-roll "
    "drifted shots with stronger anchors, never edit the sheet mid-film; export 1080p, fixed fps. "
    "FIXES: face drift -> raise reference weight; outfit swap -> repeat outfit anchor verbatim; voice change -> reuse voice sample; "
    "flicker -> lock seed/style words."
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
