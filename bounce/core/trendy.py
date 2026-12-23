"""Roblox-style story Shorts trendy layer (2026 upgrade): emotions, power colours, VFX/UI specs.

Original style mechanics only — no creator's script, design, voice or track is copied.
Used by bounce/tools/plan_story.py (plan.json "emotion"/"vfx"/"ui") and documented in
bounce/TRENDY.md. Face names resolve to assets/generated/faces/<name>.png.
"""

# emotion name (plan.json) -> face texture. New textures shipped with this upgrade:
# fear, smirk, laugh, determined, glow_eye, glow_eye_amber, aura_eye.
EMOTIONS = {
    "neutral": "neutral", "happy": "happy", "smirk": "smirk", "smug": "smug",
    "mocking": "smirk", "laugh": "laugh", "laughing": "laugh", "joy": "joy",
    "fear": "fear", "scared": "fear", "terror": "terror", "shock": "shock",
    "shocked": "shock", "anger": "angry", "angry": "angry", "furious": "furious",
    "determined": "determined", "sad": "sad", "cry": "cry", "dizzy": "dizzy",
    "pain": "pain", "worried": "worried", "evil": "evil", "sus": "sus",
    "glow_eye": "glow_eye", "glow-eye": "glow_eye", "aura_eye": "aura_eye",
    "amber_eye": "glow_eye_amber", "statue_eye": "glow_eye_amber",
    "scream": "scream", "love": "love", "blushing": "blushing", "talk": "talk",
    "blank": "blank", "grin": "grin", "teary": "teary", "sob": "sob",
}

# One colour identity per power; never mix randomly (director pack rule).
POWER_COLORS = {
    "shadow": "#38bdf8",   # hero / system blue-white
    "system": "#38bdf8",
    "fire": "#ff5a1f",     # rival orange-red
    "heal": "#7ee787",     # healer green-gold (gold rim via secondary)
    "statue": "#ffb020",   # monster amber eyes
    "mafia": "#facc15",    # gold = top rank / don
    "villain": "#a855f7",  # black-violet secret power
    "aura": "#60a5fa",
    "king": "#facc15",
}

# VFX kinds implemented in bounce/render/sets.py build_effects (plus legacy dust/sparkle/
# impact/flash). Defaults are merged into each plan.json vfx entry.
VFX = {
    "aura":        dict(dur=1.6, radius=2.2, height=5.6, n=26),          # rising flame tongues + embers
    "charge":      dict(dur=0.7, radius=0.9),                            # glow orb + ring in hand, light spill
    "fireball":    dict(dur=0.55, radius=0.85, trail=14),                # projectile + trail + impact
    "projectile":  dict(dur=0.55, radius=0.7, trail=12),
    "heal":        dict(dur=1.4, radius=2.0),                            # rising rings + motes
    "shockwave":   dict(dur=0.7, radius=7.0),                            # expanding ground ring + debris
    "speed_lines": dict(dur=0.45, n=26),                                 # manga lines toward centre
    "embers":      dict(dur=1.2, n=30, radius=2.4),
    "glow_eyes":   dict(dur=1.2),                                        # flare slits at eye height
    "impact_flash": dict(dur=0.25),                                      # white flash (post) + shake handled by camera
    "rank_tag":    dict(dur=2.0),                                        # floating [E-RANK] style sign over actor
    "ui_popup":    dict(dur=1.8),                                        # system panel sign
}

UI_KINDS = ("rank", "warning", "system", "choice", "countdown", "score", "quest", "comment")
UI_COLORS = {"rank": "#facc15", "warning": "#ef4444", "system": "#38bdf8",
             "choice": "#38bdf8", "countdown": "#ef4444", "score": "#7ee787",
             "quest": "#facc15", "comment": "#ffffff"}

EMPHASIS_WORDS = {
    "rank", "e-rank", "s-rank", "a-rank", "b-rank", "weakest", "strongest", "impossible",
    "aura", "mafia", "shadow", "system", "level", "power", "secret", "king", "don",
    "warning", "quest", "chosen", "finally", "never", "everyone", "nobody",
}


def face_for(emotion):
    return EMOTIONS.get(str(emotion).lower().strip(), emotion)


def color_for(spec, default="#38bdf8"):
    if spec.get("color"):
        return spec["color"]
    return POWER_COLORS.get(str(spec.get("power", "")).lower(), default)


def normalize_vfx(spec):
    """plan.json vfx entry -> effect dict for Scene.effect. Raises on unknown kind."""
    kind = spec.get("kind") or spec.get("do")
    if kind not in VFX:
        raise ValueError("unknown vfx kind %r (known: %s)" % (kind, ", ".join(sorted(VFX))))
    out = dict(VFX[kind])
    out.update({k: v for k, v in spec.items() if k not in ("kind", "do", "at", "who", "target")})
    out["kind"] = kind
    out["color"] = color_for(spec)
    return out


def is_emphasis(word):
    w = word.strip('\".,!?;:').lower()
    return w in EMPHASIS_WORDS or any(ch.isdigit() for ch in w) or w.endswith("-rank")
