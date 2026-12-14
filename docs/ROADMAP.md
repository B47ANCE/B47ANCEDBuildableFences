# Roadmap

Project Version: 1.1.0-dev.21

Dev.21 source correction: avoid our duplicate map-sprite claims when another
building catalog uses the same art. Validate startup with full Neat Building
and UI Only, both registration orders, icons, existing fence reload and dedicated
synchronization. The incomplete former client prevents the historical complete
suite from passing here. See SPRITE_REGISTRATION_COMPATIBILITY.md.

See FAMILY_SELECTORS.md for the current family-selector design, native authority,
recipe preservation, configuration decision and runtime gates. The overlay is
composed with production src/ as in the existing dev.6 test candidate.

All 21 original fence definitions and their costs/skills persist. The full
source has 47 recipes in 19 grouped entries; see CONSTRUCTION_MENU_AUDIT.md
for the audited inventory and native partial-list visibility fallback. One menu
entry per family cycles each real part/face; iron gate remains separate.
No shared state, recipe, collision, migration or post-conversion rewrite.

Dev.19 removes UI object graphs from native action copies; see
CONSTRUCTION_ACTION_COPY.md. The construction failure is reproduced offline;
the reported save failure is not established.

Current incident: treat the supplied construction stack as dev.19. Icon-path
warnings have a bounded dev.20 source fix; native build failure/save status are
still unresolved. Preserve first-exception/runtime diagnostics when available.

Next: native SP and dedicated two-client validation. G7 BLOCKED / NOT TESTED;
G8 BLOCKED. Historical checkpoint reports retain their original versions.

---

## Historical dev.6 notes

The following is retained for provenance, not current instructions or dev.7
validation. Current family selection and test gates are described above and
in docs/FAMILY_SELECTORS.md.

# Roadmap

Historical Project Version: 1.1.0-dev.6

- Source implemented: four iron pieces, six concrete-use recipe changes,
  material fallback/break initialization, server sandbox health option,
  29-language fallback coverage, baseline-preserving post extension.
- Audited: downloaded baseline, vanilla iron sprites/properties, Badlands and
  wooden Privacy Gate, native concrete consumption, material audio paths.
- Skill rebalance implemented: Straight Top Carpentry 4, Sloped Top Carpentry 7,
  Security/Razor Welding 4, Military Welding 7, Wrought Iron Welding 7 unchanged.
  Every variant requires in-game threshold validation.
- Blocked implementation: wooden vanilla-equivalent cutaway, until a paired
  constructed/map runtime comparison establishes the difference and safe fix.
- Required before stable 1.1.0: SP sanity, dedicated two-client collision,
  concrete, audio, sandbox, reconnect and restart matrix plus both log audits.
- Corrected isolated prototype: one Wrought Iron fence entry, Q/E selects all
  original pieces/faces and their per-piece recipes; separate native iron gate.
  Rejected automatic topology is archived, not loaded.
  prototypes/cohesive is outside production source but included in the explicitly
  authorized Workshop test package. A/B collision,
  save/reload and dedicated evidence block generalization and rollout.
- Stable packaging/publication requires G7 and all release gates. The user
  explicitly authorized untested dev.5 distribution for dedicated testing;
  this bounded exception does not pass any native gate. See
  WORKSHOP_DEV5_TEST_RELEASE.md and its upload evidence.

- Legacy 1.0.37 identity retention audited; no destructive migration needed
  for unchanged definitions. Earlier versions UNKNOWN; old-save native matrix
  and post-conversion state preservation remain blocked.
- Prototype load-order source fix implemented; user-log startup failure needs
  native retest before testing Q/E/menu behavior. Local deployed copy is dev.5;
  full restart required. See DEPLOYMENT_DEV5.md.

## Current dev.6 checkpoint

The developer test kit was removed from the active overlay: no kit menu, slash
command, spawn handler or kit translation keys ship. Earlier kit instructions
and native evidence describe historical dev.5 only. Construction, recipes,
selector/gate behavior and authority are retained. G6/G7 NOT TESTED; G8 BLOCKED.

## Current dev.6 checkpoint

The developer test kit is removed: no kit menu, command, spawn handler or kit
translation keys ship. Earlier kit instructions describe historical dev.5.
Fence construction and the selector/gate are unchanged. G6/G7 NOT TESTED; G8 BLOCKED.

## Wrought-iron corner connections (dev.9)

New matching perpendicular wrought-iron sections can add a native junction post
included in their existing section cost. Server sandbox WroughtIronCornerPosts
defaults on; disabling affects future generation only. No existing objects are
scanned or rewritten. See WROUGHT_IRON_CONNECTIONS.md for authority, configuration,
regressions and native limitations. Future packages use the inventory-declared
dist/corner-development-current directory; old dev.8 artifacts remain historical.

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
