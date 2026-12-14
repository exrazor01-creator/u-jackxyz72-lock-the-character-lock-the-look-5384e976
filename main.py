"""Lock the Character, Lock the Look entry. Gate: 1-1000 characters.
One reusable AI video formula that keeps the same character and voice
recognizable across scenes, runnable end to end by another creator.

Design: six numbered blocks in production order -- identity lock,
shot template, continuity, sound, QC, fixes -- each compressed to
its load-bearing decisions. The identity block bans the two silent
drift sources (new seed per shot, re-describing the face in prose);
the shot template pastes the identity block verbatim instead of
paraphrasing it, which is where most character lock actually dies.
"""

LINE = (
    "1) IDENTITY LOCK (paste verbatim, never paraphrase): [NAME], "
    "[age/build], [face: shape/eyes/brows], [hair: color/style], "
    "[outfit + palette hex], [proportions: head-to-body ratio], "
    "[one signature prop]. Build a reference sheet: front/side/back, "
    "5 expressions, 3 poses, same outfit. "
    "2) SHOT TEMPLATE: [IDENTITY LOCK] + [action] in [location], "
    "[camera: shot size/move/lens], [lighting], [style], negative: "
    "different face, outfit change, extra fingers, text, watermark. "
    "3) CONTINUITY: one seed per character, reference image on every "
    "shot (LoRA/adapter if supported), same wardrobe/prop/background "
    "anchors, match last frame to next first frame. "
    "4) SOUND: one voice profile [pitch/accent/pace], dialogue timed "
    "to lip-sync, room ambience under, music -18dB, SFX on action. "
    "5) QC: upscale, interpolate to 24fps, check hands/eyes/flicker "
    "frame by frame, export 1080x1920 H.264. "
    "6) FIXES: face drift -> raise reference weight; outfit change "
    "-> re-paste identity lock; flicker -> lower motion strength."
)
MAX_CHARS = 1000


import os


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
