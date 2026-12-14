# Bounded third-party environment observation

Project Version: 1.1.0-dev.21

Date: 2026-11-01. Purpose: explain a changed installed-Lua fingerprint during
the construction menu recipe audit, not reproduce the reporter's mod list.
Local path class: media/lua/client/pzopt and media/lua/shared/pzopt. Mod title,
author, source URL/Workshop ID, exact version, license and permissions: UNKNOWN.
No external implementation source was read or imported. Observations were
limited to names, timestamps and an identifier search for ISBuildPanel,
GetAllBuildableEntities, GetBuildableEntities, BuildLogic, filterRecipeList and
SpriteConfigManager in the client overlay directory; no matches were found.
That negative search does not establish compatibility or absence of indirect
hooks. No attribution of the external Workshop report is made.

The recipe audit's only changed fields were installed Lua count (1,407 to
1,409) and whole-Lua index digest. Recipe-script index, recorded native UI source
hashes, atlas/tile hashes and per-recipe overlap findings remained unchanged.
The independent partial-list regression and menu fix were written before this
bounded overlay observation. Requirements and implementation rely only on the
project's own source, original tests and verified vanilla Lua calls.

Clean-room checklist: code/assets/text imported NONE; external files modified
NONE; external code executed NONE; new dependency NONE; attribution obligations
for reuse N/A because no reuse occurred. Source-only review; runtime NOT TESTED.
Independent reviewer signoff on this environment note remains pending in the PR.
Unknown rights block copying, not this metadata-only observation.

## Neat Building report, 2026-12-13

Purpose: diagnose duplicate vanilla sprite claims during new-world startup.
Source: user-supplied December 9/12 report; public author description at
https://steamcommunity.com/sharedfiles/filedetails/?id=3536052310 and changelog
https://steamcommunity.com/sharedfiles/filedetails/changelog/3536052310.
Public authors: Afyrmo (Build 42 maintenance), Rocco (original). Public current
version 1.8.6 observed; exact reporter version UNKNOWN. Mod IDs include full
Neat_Building, Neat_Building_UIOnly, Neat_Building_Buildables_SESCompat and
Neat_Building_Railings. License/permission to reuse implementation UNKNOWN.

Observation: author documentation distinguishes added-entity variants from
UI Only, which adds no buildable entities, and cautions about variant removal
in existing saves. The supplied report names four sprites also present in our
source. No Neat implementation files were downloaded, read or used. Its complete
current sprite set and the reporter's load order were not reproduced. The two
other mods listed in the report remain unconfirmed participants.

Independent behavioral specification: our paid construction scripts must remain
available without stamping their identities onto globally shared vanilla map
sprites. Our own ownership index can be withdrawn before native registration;
real faces, recipe costs and server construction stay native. This design follows
verified vanilla code/metadata, not any external implementation. All added
regression fixtures are small synthetic registrations based on reported sprite
identifiers, not copies of a third-party catalog. No dependency is introduced.

Clean-room checklist: imported code/assets/text NONE; external files modified
NONE; external mod code executed NONE; rights to copy implementation UNKNOWN
and no copying attempted. Public factual metadata only; new production code is
original Lua using the vanilla exposed script API. Independent reviewer/owner
signoff on this compatibility research is pending; runtime compatibility is
NOT TESTED. See SPRITE_REGISTRATION_COMPATIBILITY.md for engine evidence, native
icon-accessor limits and separate existing-save gates.
