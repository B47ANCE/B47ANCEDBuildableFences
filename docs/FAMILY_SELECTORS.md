# Fence family selectors

Project Version: 1.1.0-dev.21

Compatible MINOR-scope expansion within the current 1.1.0 prerelease series.
The six original fence-family entries are straight-top wood,
sloped-top wood, military, security, razor-wire security and wrought iron.
The wrought-iron gate stays separate. Every existing part/entity/recipe remains
registered. Q/E, the native rotate binding, or controller bumpers cycle actual
parts and their real available faces. No invented orientations or automatic
connection/post generation are added.

Implementation lives in prototypes/cohesive/42, composed with authoritative
src/B47ANCEDBuildableFences/42, as in dev.6. Source layout is unchanged.
The family map contains only existing identifiers, never copied cost/skill data.
The selected ObjectInfo supplies its CraftRecipe, health, time, tool choices and
face. The full composed source has 47 recipes in 19 grouped entries. Context
menus represent an available secondary piece by its registered family root.
The construction tab prefers that root only if the native list contains it;
otherwise it keeps the first native-supplied family member instead of hiding
the family. It never injects a recipe outside the native list. Native entity
lookup and all independent recipes remain intact. See CONSTRUCTION_MENU_AUDIT.md
for the complete inventory and partial-list regressions.
The native requirement widgets and placement tooltip follow the selected recipe.

Dev.21 makes the definitions construction-only during shared OnInitWorld. It
clears only their map-tile ownership index, retaining every real face and recipe.
This prevents our side of duplicate sprite registration without disabling parts
or changing native lookup/payment. All 47 explicit style icons remain; the
optional ObjectInfo first-claim texture becomes null. Actual mixed UI/native
rendering remains a runtime gate. See SPRITE_REGISTRATION_COMPATIBILITY.md.

Dev.19 keeps panel associations and placement tooltips in client-local weak-key
maps rather than fields on a placement cursor. Vanilla tryBuild recursively
copies cursor table values into the timed action; a panel holding buildEntity
would create a cycle. Deactivation removes the mappings and tooltip; the panel
reattaches its association when reusing a cursor. Primitive selected-face state
continues into the native copy, with the unchanged native recipe/BuildLogic.
No generic copyTable replacement, custom build action or error suppression is
introduced. See CONSTRUCTION_ACTION_COPY.md for evidence and runtime limits.

[VERIFIED source] Installed vanilla ISBuildPanel.lua createBuildIsoEntity reads
getSelectedBuildObject/getRecipe, creates the matching native cursor, equips
recipe tools and evaluates canPerformCurrentRecipe. ISBuildAction.lua start
uses createBuildAction; perform returns on clients. ISBuildIsoEntity.lua create
uses the native construction/consumption path. No custom network messages,
client inventory mutations or shared gameplay state were added. Construction
callbacks, post conversion and recipes remain unchanged apart from version text.
Exact local evidence files and hashes are recorded below during validation.

Persistence and reconnect: selection is transient cursor/UI state, not world or
save data. Existing built objects and IDs are retained. Vanilla remains owner of
constructed objects and synchronization. [RUNTIME GATE] Dedicated two-client
construction, inventory rejection, reconnect/late join and restart remain untested.

Configuration assessment: family membership and real face enumeration are UI
structure, not gameplay tuning; no new sandbox setting is justified. Existing
server ConstructionHealthPercent continues unchanged. Existing recipes own
skills/materials. No duplication or migration protocol is introduced.

Localization: 29 existing language folders retain reviewed text and English
fallback for added part labels/controls. Tests assert actual key coverage, not
folder count alone. No custom Java/JAR dependency or engine changes are added.

Required native checks: both right-click and Build window show six family roots
plus gate; each part preview, materials, concrete uses, skill and tools match;
Q/E/custom rotate/controller controls work; unaffordable parts reject builds;
construction/cancellation cannot change an active recipe; existing saves/load,
post collision, gate, two clients, reconnect/late join and server restart pass.
G6 SP NOT TESTED; G7 dedicated BLOCKED / NOT TESTED; G8 BLOCKED.

No package was built, local mods deployed, Workshop item updated or game/server
launched. Existing dist/current dev.6 artifacts remain immutable historical
outputs. Any future authorized dev.7 packaging uses dist/development-current;
current output glob is declared in version-inventory.json. Fixed dev.5/dev.6
checkpoint scripts are historical and intentionally reject newer versions.

## Source evidence hashes (2026-10-14)

- media/lua/client/Entity/ISUI/BuildRecipe/ISBuildPanel.lua: `2b4bb8908dbf0158f68bc0a9c05b6d338fc1695d6fc9897b78e22010c342e05d`
- media/lua/server/BuildingObjects/ISBuildIsoEntity.lua: `6f485b0a90b9b8583fc8112aeddcb3f50a50bf7d1c0c6bc369138ee781deda38`
- media/lua/client/BuildingObjects/TimedActions/ISBuildAction.lua: `821c860dab239dcac22b507a5c90f2bcc888c64ce50896f81ff6d04a15ed0051`

Installed Steam build ID: 25485521. Exact loaded game version: UNKNOWN (not launched).

[Historical dev.7 TESTED Windows offline, 2026-10-14] scripts/test_current.py --available: 33
runnable tests PASS; five original-installed-baseline checks BLOCKED. Version
checker PASS. These results do not pass native G6/G7 or stable G8.

The dev.9 addition introduced bounded server-owned wrought-iron junction posts after paid
section construction; see WROUGHT_IRON_CONNECTIONS.md. This does not change
selector recipes or add general end-texture respriting.

## Additional fence-family connections (dev.10)

Server-owned native junction posts now support military (fencing_01_53),
sloped-top wood (fencing_01_13) and straight-top wood (fencing_01_74), alongside
wrought iron. Only exact same-family perpendicular sections connect; the two
wood styles remain separate. Independent server options MilitaryCornerPosts,
SlopedWoodCornerPosts and StraightWoodCornerPosts default true. Missing old-save
values use true; malformed values disable generation. All paid recipes, costs,
skills, time, health and gates remain unchanged. Security and razor-wire remain
unchanged by explicit user choice: neither has a matching vanilla standalone
post. No retrofit, world scan, orphan cleanup or new client commands.
49 available offline tests pass; five baseline checks remain blocked.
G6 SP NOT TESTED; G7 dedicated BLOCKED / NOT TESTED; stable G8 BLOCKED.
See docs/WROUGHT_IRON_CONNECTIONS.md (WROUGHT_IRON_CONNECTIONS.md within docs)
for native authority and required runtime tests.

## Fence-and-gate expansion (dev.15)

The current catalog adds 25 paid fence and gate entries in 12 groups only where
no vanilla recipe supplies the artwork. Original mod families, costs and server
authority remain unchanged. Shared wooden gates serve both tall fence styles.
Architectural/stair railings, balustrades, loose decorative wire, gabion baskets
and crowd-control barriers are excluded. The earlier broad catalog was never
published or deployed. Four textureless fence definitions remain blocked.
See docs/VANILLA_CATALOG.md (VANILLA_CATALOG.md within docs) for the current
inventory, recipe costs, exclusions, source fingerprints and runtime gates.
