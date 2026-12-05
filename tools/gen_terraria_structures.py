#!/usr/bin/env python3
"""Generate the structures translated from the Terraria Olympia mod: templates, worldgen data and chest loot.

    python3 tools/gen_terraria_structures.py

Templates come from tools/from_blueprint.py (the 3D translation of the blueprints in tools/blueprints/structures.json). Each Terraria chest entry becomes
its own loot pool with a random_chance of 1/denom (or `chance`) and a uniform count, so the odds match. Terraria items map to this mod's items where
they exist, otherwise to the nearest vanilla item (ITEMS). Stdlib only.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import from_blueprint as fb  # noqa: E402
from shadwlib import translate  # noqa: E402

LANGFILE = HERE / "terraria_structures_lang.json"
ITEMS = {
    "vanilla:GoldCoin": "olympia:obol", "mod:BronzeBar": "minecraft:copper_ingot", "mod:Ambrosia": "olympia:ambrosia", "mod:LaurelWreath": "olympia:laurel",
    "mod:BowOfArtemis": "minecraft:bow", "mod:WingedSandals": "minecraft:golden_boots", "mod:HornOfTheLabyrinth": "olympia:minotaur_horn",
    "mod:AmbrosiaFlower": "olympia:sacred_olive", "mod:Labrys": "minecraft:iron_axe", "vanilla:HealingPotion": ("potion", "minecraft:healing"),
    "mod:CloakOfOlympus": "minecraft:diamond_chestplate",      # a cloak is body armour here; no cloak item exists yet
    "mod:BronzeXiphos": "minecraft:iron_sword", "mod:AegisShield": "minecraft:shield", "mod:LightningFragment": "olympia:thunder_shard",
    "mod:GorgonScale": "minecraft:prismarine_shard", "mod:NectarOfTheGods": "olympia:ambrosia", "mod:MirrorOfPerseus": "minecraft:spyglass",
}
LAND = ["minecraft:plains", "minecraft:meadow", "minecraft:savanna", "minecraft:sunflower_plains"]
SHORE = ["minecraft:beach", "minecraft:stony_shore"]
# id: (spacing, separation, salt, biomes, step, terrain_adaptation, max_distance_from_center, spawn_overrides)
CFG = {
    "TempleOfOlympus": (48, 16, 9123431, LAND + ["minecraft:forest"], "surface_structures", "beard_thin", 64, {}),
    "LabyrinthOfTheMinotaur": (44, 14, 9123432, ["minecraft:plains", "minecraft:savanna", "minecraft:forest", "minecraft:meadow"],
                               "underground_structures", "none", 64, {}),
    "ColossusOfRhodes": (40, 14, 9123433, SHORE, "surface_structures", "beard_thin", 40, {}),
    "OracleShrine": (30, 10, 9123434, LAND + ["#minecraft:is_forest", "#minecraft:is_hill"], "surface_structures", "beard_thin", 40, {}),
    "PharosLighthouse": (32, 10, 9123435, SHORE, "surface_structures", "beard_thin", 40, {}),
    "MarbleArch": (38, 12, 9123436, LAND, "surface_structures", "beard_thin", 48, {}),
    "CryptOfHades": (36, 12, 9123437, ["#minecraft:is_hill", "#minecraft:is_mountain", "minecraft:savanna"], "underground_structures", "none", 40, {}),
}

if __name__ == "__main__":
    print("terraria structures written:", ", ".join(translate.generate(fb, CFG, ITEMS, HERE.parent, LANGFILE)))
