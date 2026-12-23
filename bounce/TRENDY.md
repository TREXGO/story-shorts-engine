# Trendy layer — Roblox-style story Shorts upgrade

Original style mechanics for current Roblox story Shorts/Reels. No creator's exact
script, character design, voice or music track is copied.

## Turn it on
In `plan.json`: `"trendy": true` → cuts ≤ 2 s, coverage rotates low-hero /
punch close-up / over-shoulder / top-down / reveal wide. Shot `"style"`:
`hero_low`, `punch_close`, `ots`, `top_down`, `reveal_push`.
Camera anti-clipping: existing auto-rotate-until-unblocked shot logic stays;
keep subjects ≥1.5 studs from walls in `place`, never frame through geometry.

## Emotions (per beat or per word)
```json
"emotion": {"hero": "fear"},
"do": [{"who": "ryan", "do": "emotion", "emotion": "smirk", "at": "w3"}]
```
Names: neutral happy smirk mocking laugh joy fear scared terror shock anger
furious determined sad cry dizzy pain worried evil sus glow_eye aura_eye
amber_eye scream love. Faces swap hard, 1 frame before the body (engine rule).

## VFX (beat "vfx")
```json
"vfx": [
 {"kind": "aura", "who": "hero", "power": "shadow", "at": "w5", "dur": 1.8},
 {"kind": "charge", "who": "ryan", "power": "fire", "at": "w2"},
 {"kind": "fireball", "who": "ryan", "target": "statue", "power": "fire", "at": "w4"},
 {"kind": "heal", "who": "maya", "power": "heal", "at": "w6"},
 {"kind": "shockwave", "who": "hero", "power": "shadow", "at": "w9"},
 {"kind": "speed_lines", "who": "hero", "at": "w9"},
 {"kind": "embers", "who": "statue", "power": "statue", "at": "w3"},
 {"kind": "glow_eyes", "who": "hero", "power": "shadow", "at": "w10"},
 {"kind": "impact_flash", "who": "hero", "at": "w9"}
]
```
Power colours (one identity each, never mix): shadow/system blue-white,
fire orange-red, heal green-gold, statue amber, mafia/king gold, villain violet.
Every VFX carries a real point light, so glow spills onto faces and walls.
Matching SFX auto-fire (charge/blast/heal/shockwave/warning); `"sfx": false` to mute.
Reserve the full reveal stack (glow_eyes → aura → shockwave → speed_lines →
impact_flash) for 2 moments per episode: mid-turn and climax.

## System UI (beat "ui")
```json
"ui": [
 {"kind": "rank", "text": "[E-RANK]", "over": "hero", "at": "w2"},
 {"kind": "warning", "text": "⚠ WARNING: RANK ???", "at": "w5", "dur": 2},
 {"kind": "choice", "text": "ACCEPT? YES / NO", "over": "hero", "at": "w7"},
 {"kind": "score", "text": "+50000 AURA", "over": "hero", "at": "w9"},
 {"kind": "comment", "text": "PART 2? Comment SHADOW", "at": "w11"}
]
```

## Cast (new)
`shadow_hero` (locked hero, secret shadow), `fire_rival`, `healer_maya`,
`mafia_heir` (young don), `aura_queen` (violet secret power),
`statue_guardian` (1.6× stone guardian). One signature hair/outfit/glow each;
hero stays identical across episodes, only eye-glow/aura changes on rank-up.

## Audio / captions
- Phonk bed (original synth, 126 BPM default): `MUSIC_STYLE=phonk python make_video.py final <name>`
  (`PHONK_BPM=122..150`). Ducked under voice; final loudnorm −14 LUFS / −1 dBTP (existing).
- New SFX names: charge, blast, shockwave, heal, warning, heartbeat, stone.
- One-word centre captions stay; emphasis words (rank/aura/mafia/shadow/numbers…)
  render bigger in gold (`word_emph`).

## Stories
`stories/trendy_bank.md` — original hooks/tropes + structure.
`examples/ep01_weakest_hunter/plan.json` — Episode 1 "Weakest Hunter" showcase plan.
