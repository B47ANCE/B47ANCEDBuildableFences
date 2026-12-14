# Construction-only sprite registration

Project Version: 1.1.0-dev.21

## Report and finding

[USER-REPORTED runtime, December 9/12; forwarded 2026-12-13] A new world fails
to load with B47ANCEDBuildableFences and full Neat_Building enabled. The supplied
summary names four duplicate sprites during PostTileDefinitions:

| Reported sprite | This mod's matching construction entity |
|---|---|
| fixtures_doors_fences_01_114 | B47_FieldGate_DoubleGate |
| fencing_01_120 | B47_RoundPicket_PlainSection |
| fencing_01_5 | B47_WhitePicket_PlainSection |
| fencing_01_1 | B47_OrnamentalIron_PlainSection |

All four references are confirmed in our source. The reported exception names
include Fences_MetalFarmGate; that name identifies an entity involved in parsing,
not sufficient proof of its author or of the complete conflicting pair. Exact
reporter game/mod versions, complete exception log and save are unavailable.
The supplied load-order numbers do not establish native entity enumeration order.
MinidoracatBuilderFor42 and MoreDamagedObjects remain unconfirmed suspects.

[VERIFIED native source/metadata] SpriteConfigManager first parses the real
faces into a named ObjectInfo, then reads SpriteConfigScript.getAllTileNames().
It rejects a sprite object already in the registration set and otherwise stamps
EntityScriptName/EntityScript properties onto that vanilla sprite. Reordering two
definitions that claim the same sprite does not remove this conflict.

## Bounded Lua-only correction

B47_ConstructionSpriteOwnership.lua runs on shared OnInitWorld, before native
PostTileDefinitions. It removes only our exact 47 construction definitions'
automatic map-tile ownership entries by clearing their own getAllTileNames()
lists. The actual faces and scripts remain intact. No foreign definition, global
sprite property, engine validation routine, recipe or built object is patched.

Native face parsing still validates the artwork and constructs every named
ObjectInfo/recipe. Native construction explicitly attaches the selected entity's
script; SpriteConfig component lookup uses that script's name and real faces.
Script version hashing uses validity/name/faces, not the cleared ownership index.
All script identities, recipe costs, skills, tools, geometry and server gameplay
callbacks remain unchanged. No migration, old-world scan, client world/inventory
writes, network messages or new Java/JAR dependency is introduced.

Client and dedicated server both initialize the same shared metadata from their
matching mod catalog. The callback is registered once; repeated world setup and
reloaded script instances can clear the lists again. This is construction
metadata ownership, not adjustable gameplay balance; no sandbox setting is added.

The ownership index also seeds ObjectInfo's optional first-sprite icon, which
becomes null. All 47 recipes already have explicit XUI style icon bindings, and
native CraftRecipeComponentScript resolves those independently. Faces still
provide getMainSpriteNameUI. Direct ObjectInfo.getIconTexture consumers and
vanilla/Neat UI rendering require in-game testing; no unchanged-nullability claim
is made for that optional accessor.

## Evidence and clean-room boundary

Current read-only engine inspection used the installed dedicated-server package,
App ID 380870, build 26486687, java/projectzomboid.jar. Full game version UNKNOWN;
this is not evidence of a running server. Packaged bytecode confirms:

- IsoWorld.init: OnInitWorld precedes ScriptManager.PostTileDefinitions.
- ScriptManager's game-entity bucket invokes InitScriptsPostTileDef in that phase.
- LuaManager.Exposer exposes SpriteConfigScript; getAllTileNames is public and
  returns its mutable ArrayList. The native Lua entity inspector demonstrates
  getAllGameEntities and getComponentScriptFor(ComponentType.SpriteConfig).
- Native ObjectInfo face lookup and script hashing retain their face-based paths.

The previous client at the audit's historical path is incomplete: no current
client manifest/JAR and missing Lua, item and tile evidence files. Historical
client build 25485521 evidence is retained, not relabeled as current proof.
Class/evidence fingerprints and observed call forms are recorded in the local
API-audit draft. No engine class is changed or executed by this investigation.

External observation is limited to the supplied report and the authors' public
[Neat Building description](https://steamcommunity.com/sharedfiles/filedetails/?id=3536052310)
and [change notes](https://steamcommunity.com/sharedfiles/filedetails/changelog/3536052310).
They distinguish full/buildable variants from UI Only, which adds no entities.
Current public metadata names Afyrmo/Rocco and version 1.8.6; the reporter's
actual version remains UNKNOWN. License/reuse permission UNKNOWN. No external
implementation, recipe, asset, UI text or algorithm is imported; no external
files are modified or external mod code executed. Our correction is derived
independently from the vanilla registration contract. See THIRD_PARTY_RESEARCH.md.

## Validation and remaining gates

[TESTED Windows offline Python/Lupa] tests/test_sprite_registration.py uses our
actual entity data and four small synthetic foreign-sprite fixtures from the
reported identifiers, not downloaded Neat scripts. It reproduces all four
collisions before the hook and none afterward in both registration orders.
Ten methods cover all 47 retained recipes/faces, explicit style icons, standalone
loading, SP/client/server metadata paths, idempotence, unrelated conflicts and
continued native-model invalid/missing-sprite errors. This is not PZ execution.

The independent source/Lua selection passes 46 methods. Full historical suite
does not pass in this environment: 67 methods pass, 25 raise missing-file errors,
and one item-availability method has 25 failed subcases because its former
installed item directory is absent. Five original-installed-baseline checks are
separately unavailable. No assertion was disabled, no old evidence refreshed,
and the current dedicated source was not substituted for the old client audit.
Exact commands and limitations are in TESTING.md.

[RUNTIME GATE] Load a disposable world with this mod alone; then full Neat
Building plus its required framework in both orders; then UI Only. Verify no
duplicate errors, all families/parts and gates, icons, normal native payment,
corner generation, cancellation, save/reload and retained old fence identities.
Dedicated tests require matching client/server mod versions, two clients,
join/rejoin, synchronization and restart. Conflicts between other mods still
require their own fixes; this hook deliberately leaves native errors visible.

The reported UI Only workaround addresses the duplicate-entity source, not a
verified universal compatibility guarantee. For existing worlds, back up first
and follow Neat Building's variant-removal instructions; removing buildable
variants can require its own safe-uninstall support. No save repair is claimed.
The earlier November tryBuild failure remains a separate unresolved report.

G6 SP NOT TESTED; G7 dedicated BLOCKED / NOT TESTED; stable G8 BLOCKED.
No deployment, packaging, game/server launch or Workshop publication occurred.
