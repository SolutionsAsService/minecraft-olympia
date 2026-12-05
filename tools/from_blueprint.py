#!/usr/bin/env python3
"""Olympia's translation of the Terraria Olympia structures into Minecraft 3D templates (side-view blueprint -> 3D).

The converters are in shadwlib/blueprint.py and the per-kind builders in shadwlib/kinds.py. This file is Olympia's part: the palette (Terraria tile ->
block), names and descriptions. Blueprints come from tools/blueprints/structures.json, a snapshot of the Terraria generator's output
(tools/snapshot_blueprints.py refreshes it), so this repo builds without the Terraria one.

Block mapping: OlympianMarble the mod's marble bricks with weathered and cracked marble, MeanderBrick the mod's Greek mosaic, BronzePlate copper,
VerdigrisBronze oxidized copper, BlackMarble the mod's black marble, WhitewashedStone white marble, columns the mod's Doric column.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from shadwlib import kinds  # noqa: E402
from shadwlib.kinds import mc, mix, pick  # noqa: E402
from shadwlib.structure import state  # noqa: E402

NS = "olympia"
SNAP = json.loads((HERE / "blueprints/structures.json").read_text(encoding="utf-8"))
NAMES = {"TempleOfOlympus": ("temple_of_olympus", "Temple of Olympus"), "LabyrinthOfTheMinotaur": ("labyrinth_of_the_minotaur", "Labyrinth of the Minotaur"),
         "ColossusOfRhodes": ("colossus_of_rhodes", "Colossus of Rhodes"), "OracleShrine": ("oracle_shrine", "Oracle Shrine"),
         "PharosLighthouse": ("pharos_lighthouse", "Pharos Lighthouse"), "MarbleArch": ("marble_arch", "Marble Arch"),
         "CryptOfHades": ("crypt_of_hades", "Crypt of Hades")}
SNAKE = {k: v[0] for k, v in NAMES.items()}
VARIANTS = {k: (1 if k in ("LabyrinthOfTheMinotaur", "CryptOfHades") else 2) for k in NAMES}
DESC = {
    "TempleOfOlympus": ("A great gabled temple on steps, ringed by Doric columns round a walled cella with a bronze altar and two chests; a hatch in the floor leads down a ladder to a crypt with three more. Plains, meadows and savanna.", "Extruded 35 long."),
    "LabyrinthOfTheMinotaur": ("A second, larger labyrinth: a floor plan of black marble corridors four blocks high with chests in the dead ends, the Minotaur waiting in the central lair, and a ladder shaft under a small cairn. Forests, plains and savanna.", "Raised from the floor plan."),
    "ColossusOfRhodes": ("A hollow marble statue with a bronze crown and a raised torch arm, ladders through the legs and chests in the crown and at the feet. Beaches and stony shores.", "Extruded 11 deep."),
    "OracleShrine": ("A ruined court of broken columns round a bronze altar and a ladder down to a sunken chamber with three relic chests. Plains, forests and hills.", "Extruded, then weathered."),
    "PharosLighthouse": ("A white tower with a verdigris copper roof, floors joined by a ladder and an open lookout at the top. Beaches and stony shores.", "Lathed."),
    "MarbleArch": ("A marble gateway seven blocks thick with two hollow towers, a meander band and a bronze crest; a chest in each tower. Plains and savanna.", "Extruded."),
    "CryptOfHades": ("An underground maze of black stone, smaller than the Minotaur's, with chests in the dead ends and a great chest at the centre, reached by a ladder shaft. Hills and mountains.", "Raised from the floor plan."),
}

O = lambda name, **props: state(f"olympia:{name}", **props)  # noqa: E731
MARBLE = lambda moss=10, crack=8: mix(O("marble_bricks"), (moss, O("weathered_marble")), (crack, O("cracked_marble")))  # noqa: E731
MEANDER = O("greek_mosaic")
BRONZE = pick((70, mc("copper_block")), (30, mc("cut_copper")))
VERDIGRIS = pick((60, mc("oxidized_cut_copper")), (40, mc("oxidized_copper")))
BLACK = O("black_marble")
WHITEWASH = mix(O("white_marble"), (15, O("polished_marble")))
DORIC = O("doric_column", axis="y")
PLANKS = mc("oak_planks")


def palette(sid):
    if sid == "TempleOfOlympus":
        return {"B": MARBLE(8, 8), "G": BRONZE, "H": MEANDER, "L": BLACK, "w": DORIC, "p": PLANKS}
    if sid == "ColossusOfRhodes":
        return {"B": MARBLE(6, 6), "G": VERDIGRIS, "H": MEANDER, "L": BLACK}
    if sid == "OracleShrine":
        return {"B": MARBLE(30, 18), "G": BRONZE, "H": DORIC, "L": BLACK, "floor": pick((45, O("weathered_marble")), (55, O("marble_tiles")))}
    if sid == "PharosLighthouse":
        return {"B": WHITEWASH, "G": BRONZE, "H": MEANDER, "L": VERDIGRIS, "p": PLANKS}
    if sid == "MarbleArch":
        return {"B": MARBLE(8, 6), "G": BRONZE, "H": MEANDER, "L": BLACK, "p": PLANKS}
    if sid == "LabyrinthOfTheMinotaur":
        return {"L": mix(BLACK, (15, O("cracked_marble"))), "B": MARBLE(), "G": MARBLE(), "H": MEANDER, "wall": O("marble_bricks"),
                "floor": O("marble_tiles"), "ceiling": O("polished_marble"), "lantern": mc("lantern", hanging="true", waterlogged="false"),
                "spike": mc("pointed_dripstone", thickness="tip", vertical_direction="up", waterlogged="false")}
    if sid == "CryptOfHades":
        dark = pick((60, BLACK), (25, mc("deepslate_bricks")), (15, mc("cracked_deepslate_bricks")))
        return {"L": dark, "B": dark, "G": dark, "H": MEANDER, "wall": mc("deepslate_bricks"),
                "floor": pick((70, mc("deepslate_tiles")), (30, mc("cracked_deepslate_tiles"))), "ceiling": mc("deepslate_bricks"),
                "lantern": mc("soul_lantern", hanging="true", waterlogged="false"),
                "spike": mc("pointed_dripstone", thickness="tip", vertical_direction="up", waterlogged="false")}
    raise KeyError(sid)


def loot_id(sid, role):
    return f"{NS}:chests/{SNAKE[sid]}_{role}"


def build(sid, variant=0):
    kinds.set_seed(variant)
    spec = SNAP[sid]
    bp = json.loads(json.dumps(spec["blueprint"]))
    kind = spec["kind"]
    opts = {"watchtower": {"pillar_rows": [(8, 10)]}}.get(kind, {})
    if sid == "LabyrinthOfTheMinotaur":
        opts = {"boss": "olympia:minotaur"}
    return kinds.KINDS[kind](bp, palette(sid), lambda role: loot_id(sid, role), **opts)


if __name__ == "__main__":
    for sid in SNAKE:
        S, meta = build(sid)
        print(sid, S.size, len(S.blocks), "start_height", meta["start_height"])
