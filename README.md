# Olympia

Age of the Gods: Greek mythology for Minecraft Java Edition (Fabric, 1.21.4). Olympia is the sibling of the
[Asgard](https://github.com/SolutionsAsService/minecraft-asgard) and [Khemet](https://github.com/SolutionsAsService/minecraft-khemet)
mods: the same stack, the same design philosophy (shrines, offerings, legendary artifacts, creatures, ancient structures,
mythology-based progression) and a different mythology. The master design is [`master-prompt.md`](master-prompt.md); what this
repository builds, and what it defers, is in [`VISION.md`](VISION.md). The site is generated from the mod's own files (`_src/`).

## Slice one

A thread through every pillar the master design names, small but whole:

- **Blocks**: twelve marble and tile stones (white, polished, weathered, cracked, black, pink, veined and golden marble, marble
  bricks and tiles, a Greek-key mosaic, roof tile), stairs and slabs for four of them, three column orders (Doric, Ionic,
  Corinthian), an amphora, the Greek fire brazier, laurel, olive logs and leaves. Stonecutter and crafting recipes for all.
- **All twelve Olympians** (Zeus, Hera, Poseidon, Athena, Ares, Apollo, Artemis, Aphrodite, Hephaestus, Hermes, Demeter, Dionysus), each with an **altar** (its own sign on top) and a temple or shrine. Offerings raise your **divine favor** with that god
  through five stages (Unknown Mortal, Recognized, Favored, Blessed, Champion of Olympus); each stage from Favored adds blessings.
  `/olympia favor` shows where you stand.
- **The Thunderbolt of Zeus** (lightning where you look, only once Zeus has named you Favored) and the **Thread of Ariadne** (tie it,
  then it points the way back), **ambrosia**, and **thirteen divine potions** with their ingredients.
- **Structures**: eleven temples, a roadside shrine of Hermes, olive groves, Greek ruins, each with a chest.
- **Seven translated Terraria structures** (Temple of Olympus, Labyrinth of the Minotaur, Colossus of Rhodes, Oracle Shrine,
  Pharos Lighthouse, Marble Arch, Crypt of Hades): built from the Terraria blueprints in `terraria-olmypia` by the shared
  `tools/shadwlib` converter, with the mod's own marble, copper and doric column blocks and Terraria loot mapped to Olympia items.
  Coast ones spawn on beaches and stony shores, the Crypt underground. Rungs reached: generated, linted, read back from the NBT
  and rendered isometrically; not loaded in a server or Gradle-built (no JDK on the machine).
- **The Labyrinth**: a seeded maze of three-wide corridors under a marble pavilion, three variants, treasure at the dead ends,
  and the **Minotaur** in the hall at its centre. It hunts through the maze, charges, slams, enrages below half health, and has a boss bar.
- **Creatures**: hoplite, cyclops, Minotaur (the zombie model with painted skins).

Not in this slice (see the roadmap in the master design and `VISION.md`): custom biomes, Mount Olympus, Atlantis, the Underworld,
sailing, prophecy, , the other creatures and bosses, cities and NPCs.

## What is tested, and how

Rendered in a client; loaded on a Fabric 1.21.4 server with no data errors; generated (six of the seven structures found by `/locate`
in a flat plains world; the Poseidon temple needs a beach); logic-tested over RCON through the same code the items and altars use
(`/olympia offer`, `setfavor`, `use`, `thread`); the Minotaur watched hunting through the maze. **Not hand-played**: altar clicks,
ambrosia, brewing, fighting a hoplite or cyclops, the boss fight with real gear, multiplayer, restarts. The site says the same.

## Build

```
git clone https://github.com/SolutionsAsService/minecraft-olympia
cd minecraft-olympia
gradle build        # the jar is in build/libs/
```

Needs Java 21, Gradle 8 (no wrapper in the repository), Fabric Loader 0.16+ and Fabric API. The mod is also in the **Greek Pantheon**
mod pack in [shadw-modding](https://github.com/SolutionsAsService/shadw-modding).

## Regenerate

Textures, models, structures, loot, recipes, worldgen and the site are generated. Edit the script, not the output:

```
python3 tools/gen_content.py && python3 tools/gen_assets.py   # textures, models, lang
python3 tools/gen_structures.py                               # the .nbt structure files
python3 tools/snapshot_blueprints.py && python3 tools/gen_terraria_structures.py   # translated Terraria structures
python3 tools/gen_site_structures.py                          # their site section
python3 tools/gen_data.py                                     # loot, recipes, tags, worldgen, advancements
python3 _src/build_site.py                                    # the site
sh playtest/run.sh                                            # rebuild the test world and take every photograph
```

**Mounts:** the **Pegasus**, a winged white horse: tame it by riding it, saddle it and ride it, and it flies (jump climbs, look down to dive). Rare in meadows and cherry groves. Checked by summoning and riding by command and photographed; flight and taming were not driven.

## Credit

All work in this repository is credited only to SolutionsAsService.

## Music

Olympia carries its own soundtrack, from [minecraft-mod-music](https://github.com/SolutionsAsService/minecraft-mod-music) ([listen](https://minecraft-mod-music.shadw.app/)): six tracks: Morning on the Agora (day), Olive Groves at Dusk (night), Temple of Zeus (near any god's altar), The Labyrinth (underground), The Minotaur (boss fight), Champion of Olympus (high ground, y 130 and up).
It is client-side only. A client tick looks at the surroundings once a second (boss close by, altar close by, height, sky, time, the mod's own biome tags) and fades a streamed track in and out; vanilla music waits while one plays; volume follows the Music slider. What plays where is data: `assets/olympia/music_cues.json`. `/olympiamusic on | off | skip` controls it. Written by `tools/wire_mods.py` in minecraft-mod-music; the tracks are `assets/olympia/sounds/music/*.ogg`.
Checked: the mod compiles against 1.21.4 with the Mojang mappings, `shadw-mod validate` and `lint` pass, every sound event resolves to a file. **Not checked:** that it runs in a client, how the tracks sound in play, and the cue radii and heights, which are first guesses.
