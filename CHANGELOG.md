# Changelog

## [1.1.0-dev.21]

Compatible PATCH startup correction: B47 construction entities withdraw their
automatic map-tile ownership claims before native SpriteConfig registration.
Preserve all 47 registered recipes, real placement faces, per-part costs,
entity identities and server construction callbacks. This addresses duplicate
vanilla sprite ownership with other building catalogs without changing their
files or suppressing native registration errors. Original UI style icons remain
available; native ObjectInfo's optional first-claim icon becomes empty.
The December new-world collision report is separate from the earlier tryBuild
report. SP/dedicated and existing-save validation remain NOT TESTED; stable G8
BLOCKED. No package, deployment, game/server launch or Workshop upload.

## [1.1.0-dev.20]

Compatible PATCH UI binding correction: generated expansion styles reference
media/ui/B47ANCEDBuildableFences_icon.png instead of an unresolved bare texture
name. Preserve the wooden icon bytes and Workshop thumbnail. Add path/case
regressions for all 25 styles and execute the reported native controller build
chain for all 47 recipes offline. Treat the new build-failure report as dev.19
by user instruction; its exception and save failure remain unresolved. No new
construction workaround, recipe/cost/authority change, deployment or publication.
SP/dedicated NOT TESTED; stable G8 BLOCKED.

## [1.1.0-dev.19]

Compatible PATCH fix: keep construction-panel and tooltip references outside
native placement cursors. Vanilla recursively copies cursor table values when
starting a build; the panel/cursor cycle could prevent action creation. Add
regressions executing the installed vanilla tryBuild path with a bounded copy
model, including all 47 recipes, previews, action freezing and UI cleanup.
Preserve recipes, costs, server authority, object identities and saved fences.
Workshop report/save corruption is not reproduced; logs remain unavailable.
SP/dedicated NOT TESTED; stable G8 BLOCKED. No deploy or Workshop upload.

## [1.1.0-dev.18]

Compatible PATCH UI correction: keep a grouped construction entry when the
native recipe list supplies only a secondary part. Prefer the normal root
when present; otherwise retain the first native-supplied member. Preserve all
unrelated recipes and native eligibility, payment, costs and server authority.
Audit all 47 recipe/component/skin bindings and 29 translation maps; exercise
all 47 parts and six gates through 19 grouped entries. Add seven regressions.
The Workshop reporter's session remains unreproduced; no razor-wire gate is
invented. No runtime launch, deploy or upload; SP/dedicated NOT TESTED.

## [1.1.0-dev.17]

Compatible PATCH artwork revision: use only the real wooden fence in the
transparent, text-free mod icon. Remove the wire and iron subjects from the
icon at the user's direction. Preserve the Workshop thumbnail, original poster,
recipes, costs, server authority and every dev.16 gameplay definition. SP and
dedicated multiplayer remain NOT TESTED; stable G8 is BLOCKED.

## [1.1.0-dev.16]

Compatible PATCH artwork iteration: replace the 64x64 mod-list icon with the
user-approved transparent wooden, razor-wire security and wrought-iron subject.
Retain the larger editable source, original poster and live Workshop thumbnail.
No recipe, gameplay, server-authority, save or configuration behavior changes
from dev.15. Publish the merged 25-part expansion as an MP testing build with
SP and dedicated multiplayer NOT TESTED; stable G8 remains BLOCKED.

## [1.1.0-dev.15]

Compatible PATCH correction to the unpublished expansion: remove the four low
wooden fence pieces (preview 11-14) and wide wooden gate (29), already covered
by vanilla building. Keep 25 additions in 12 groups and the shared single tall
wood gate. Guard reviewed functional duplicates in addition to exact/identical
art matches. White picket fence has no located vanilla construction or paint
conversion; WoodPicket creates a marker post. Preserve remaining part costs,
original recipes and server authority. Offline tests only; runtime NOT TESTED.
No package, deployment or Workshop upload.

## [1.1.0-dev.14]

- Audit-only follow-up: compare all 30 additions against all installed construction scripts, Lua routes and pixel-identical art aliases. No duplicate recipe art found; add repeatable checker and regressions. Runtime payload and recipes unchanged.

Compatible PATCH correction to the unpublished expansion: restrict new content
to 30 fence/gate parts in 13 groups. Remove architectural/stair railings,
balustrades, decorative loose wire, gabion baskets and crowd-control barriers,
including generated definitions, menu membership and stale labels. Add explicit
out-of-scope inventory accounting and regression guards. Preserve the Fences &
Gates display name, all original recipes, server authority and native gates.
No package, deploy or upload; no new native runtime evidence.

## [1.1.0-dev.13]

Compatible PATCH metadata iteration: rename the displayed project to B47ANCE'd
Fences & Gates in mod.info, the sandbox page, current README and future Workshop
metadata. Workshop preparation derives the title from the reviewed mod.info
name, including it in the upload VDF. Technical Mod ID, Workshop ID, repository,
existing art, recipes, save identity and gameplay remain unchanged. No upload.

## [1.1.0-dev.12]

Compatible MINOR-scope expansion within the unreleased 1.1.0 series: add 151
construction entries across 28 groups for intact vanilla fence, railing and gate
art that has no vanilla recipe. Existing vanilla recipes, prior mod recipes,
server construction and automatic junction behavior are retained. Each part has
its own paid recipe. Decorative railing fragments retain native geometry; four
tile definitions with missing textures are explicitly blocked. Runtime untested.

## [1.1.0-dev.11]
- Add user-supplied fallback icon/thumbnail; preserve manually supplied artwork. Asset-only iteration; gameplay unchanged.
- Offline branding/version checks only; earlier validation remains historical at 1.1.0-dev.10. No new SP/dedicated MP evidence.

## [1.1.0-dev.10]

Compatible MINOR-scope expansion within the 1.1.0 prerelease series: extend
server-owned vanilla junction posts to straight-top wood, sloped-top wood and
military fences using their own vanilla post sprites. Preserve all paid recipes,
costs, health and iron configuration. Separate server sandbox toggles default on.
Security and razor-wire stay unchanged by user choice: no matching standalone
vanilla post exists in their sets. SP and dedicated MP remain NOT TESTED.

## [1.1.0-dev.9]

Compatible MINOR-scope addition in the 1.1.0 prerelease series: server-owned,
vanilla-style wrought-iron junction posts included in the unchanged section
costs. Exact family/orientation checks and duplicate prevention; server sandbox
option defaults on. Existing objects/recipes remain unchanged. Runtime untested.


## [1.1.0-dev.8]

Compatible PATCH-scope Workshop preparation: remove runtime diagnostic logging
and test-only tooltip export, retain offline regressions, and add version-driven
package preparation with an explicit shipped-file manifest. No balance, save,
recipe or authority change. G6/G7 NOT TESTED; stable G8 BLOCKED.


## [1.1.0-dev.7]

Compatible MINOR-scope UI expansion within the existing 1.1.0 prerelease series:
consolidate all six fence families while retaining original part entities, costs,
skills and native server construction. Gate remains separate. Runtime untested.


## [1.1.0-dev.6]

Removed developer test-kit Lua and translations from the active overlay.
Compatible PATCH-scope cleanup within the existing 1.1.0 development series.
Construction, recipes, authority and selector/gate behavior unchanged.
G6/G7 NOT TESTED; stable G8 BLOCKED.


## [1.1.0-dev.6]

Removed the optional developer test kit and its translations from the active overlay.
Compatible PATCH-scope cleanup within the existing 1.1.0 development series;
fence construction, authority, recipes and selector/gate behavior unchanged.
Native SP and dedicated MP remain NOT TESTED; stable G8 BLOCKED.


## [1.1.0-dev.5]

Explicitly authorized untested Workshop prerelease for dedicated-server testing:
production source plus corrected iron selector/gate overlay and developer kit.
Native SP/MP/save gates remain untested; no stable promotion or readiness claim.

Compatible startup fix for the isolated selector: defer client hooks until
OnGameStart and load cursor hooks in the native server Lua phase. Audit
downloaded 1.0.37 save identities with an explicit unchanged-definition map;
no world-object replacement or save edits. Native migration gates untested.

## [1.1.0-dev.4]

Corrected isolated Wrought Iron variant-selection prototype: Q/E reaches all
original pieces/faces using their own recipes. Automatic topology archived
and removed from active overlay. Public source gameplay remains unchanged.
Native collision/save/dedicated gates remain untested.

## [1.1.0-dev.3]

Developer-only prototype runtime kit command b47fencetestkit: loaded-recipe
discovery, tools to inventory, bounded ordinary material drops at player feet,
authority admin checks. Test infrastructure stays isolated; no stable bump.

Isolated Wrought Iron cohesive construction prototype; production recipe/gameplay
files retain dev.2 behavior. One fence entry, Q/E intent, native gate, authority-only
topology and decorative posts. Offline evidence only; G7/G8 remain blocked.

## [1.1.0-dev.2]

Skill-only compatible rebalance: Straight Top Carpentry 7 to 4; Security
and Razor Welding 7 to 4. Sloped Top, Military and Wrought Iron remain at 7.
All materials, XP rewards, health fields, sprites, cutaway, sound and
networking behavior are preserved. No deployment or runtime claim.

## [1.1.0-dev.1]

Compatible minor development expansion from the downloaded baseline.
Adds four wrought-iron variants, concrete-use Security/Razor recipes and
material sound initialization. Wooden cutaway correction remains blocked
pending a proven runtime root cause. No release artifacts or deployment.

## [1.0.37]

Downloaded baseline recovery. Preserves the existing straight collision axes
and server-validated nonblocking standalone-post conversion. This record does
not add or reinterpret historical runtime evidence.
