# Feather Framework TX Recipe

> This is the official recipe for the Feather Framework

Current recipe version: **2.5.1**. See [release notes](RELEASE_NOTES.md).

## Features

- Contract-based Core account identity, sessions, RPC, events, providers, policies, and guards
- UUID Character creation, selection, appearance, deletion, spawn, travel, logout, and doctor respawn
- Transactional Inventory with metadata, revisions, equipment, access control, and UUID ownership
- Medical death persistence, player-requested nearest-hospital respawn, and staff revival
- Persistent Weapons equipment, ammunition, condition, repair, and attachments
- Character-scoped roles with active-character authority and account-wide hierarchy protection
- Durable account-scoped Authority capabilities, staff roles, assignments, hierarchy, and policy evaluation
- Authority-backed Admin moderation, reports, cases, player notes, inventory inspection, and weapon grants
- Authoritative routing buckets and restart-safe character selection isolation
- Durable Access delegation with Inventory, Assets and Property providers
- Feather Weather clock, regional weather, wind progression and simulation seasons
- Standalone notification, world, PVP, settings, and reusable Toolkit services
- Optional operator-owned GitHub release reporting through Feather Versioner
- Feather Menu and HUD integration
- Economy-owned UUID wallets, integer balances, balanced journal, and durable payment/refund receipts
- Feather Shops catalog, quotes, purchases, compensation, and background reconciliation
- Canonical Organizations business identities, lifecycle, interests, audit history, and events

Core, Character, Medical, Admin, Economy, Organizations, Authority, Access, and Shops apply their own database migrations when
the server starts. The recipe bootstraps Inventory's base catalog tables and
supported starter items, then imports the shared-ammunition schema directly from
the installed Inventory package. Inventory verifies that schema before becoming
ready and creates missing tables automatically on standalone installations too.

The generated startup order loads MySQL before Core, Core/Audit before Access,
and Access before its Inventory/Assets/Property providers. Weather starts before
HUD, Character and Admin, so weather displays and scene/admin controls can connect.
Economy starts before Character/HUD, Organizations before Authority, Authority before Admin,
and Shops after Admin plus its Organizations/Inventory/Menu v2/Toolkit dependencies.
Routing precedes Character, PVP precedes Settings, and Versioner starts last.

Access and Weather download their FeatherFramework `main` branches. Access owns
its migrations; no extra recipe SQL is imported. Weather is standalone and needs
no database migration. It replaces weathersync: the recipe no longer downloads or
starts that provider. Keep exactly one clock/weather provider enabled.

Economy, Organizations, Authority, Admin, and Shops download their FeatherFramework main branches. Ensure the
tested integrations are merged upstream before deploying the updated recipe;
HUD and Inventory release downloads must also include the corresponding tested
contracts. For public deployment disable development commands (Economy/Organizations/Shops
DevMode and Shops shops_dev_tests metadata) and configure Economy supply policy
authorization. Development test funding is not starter-money configuration.

Keep Organizations and Authority authorization enabled and Admin's composite policy
provider installed. Retain Admin's narrow Shops create/update grants. New Shops payments settle to organization
treasuries; existing accepted destinations remain unchanged. The development-only
`feather-organizations-tests` fixture is intentionally excluded. Clean deployment
still requires the tested Admin, Authority, Economy, Organizations, and Shops changes to be
available on the downloaded refs.

The Feather-native bcc-stashes rewrite is not downloaded yet: its deployment
repository must be identified first. Do not substitute the original VORP resource.

## Setup Guide and Requirements

[https://featherframework.net/guide](https://featherframework.net/guide)

## API Documentation and Usage

[https://featherframework.net/api](https://featherframework.net/api)

## Troubleshooting

If you encounter any issues or have questions, post in our [discord](https://discord.gg/zBCPbPJGZw).
You may also open an issue in GitHub.

## Medical setup

The recipe installs feather-medical from the FeatherFramework main branch and
starts it after MySQL/Core/Toolkit and before Character. Medical creates its own
database tables. Its settings are in feather-medical/config.lua; no Medical
convars or extra SQL imports are needed. Medical is enabled by default and saved
death is on, preventing logout from reviving a dead character. Players press E
after the default two-minute wait to respawn at the nearest enabled hospital.

Medical, Character and Admin must include the matching tested integration before
this recipe is deployed. Make those changes available on the downloaded main
branches first. See Medical's README for changing settings and troubleshooting.


## Weapons ammunition installation

Fresh alpha installs import Weapons `sql/install_items.sql` after Inventory's
ammunition schema. This is the current complete catalog, including Bow, all
supported arrows and Regular/Poison knife ammunition. Weapons downloads its full
resource tree from main, including categorized runtime folders and config files.
Weapons settings live in `feather-weapons/configs/config.lua` and store settings
in `feather-weapons/configs/shop_config.lua`. The recipe downloads both with the
resource and its updated manifest.
The paired Inventory build must include `SynchronizeWeaponCatalog`. Weapons uses
that export during startup to apply its canonical item catalog transactionally.
The generated SQL and startup synchronization use the same definition values.
The five supported quantity/ammunition features default on in the paired
Weapons and Inventory code; server.cfg does not repeat their defaults. Use both
updated implementations when publishing this recipe update. Explicit replicated
zero overrides are optional; retired research and diagnostics remain off.

This recipe requires Inventory **0.20.0 or newer**, including
`database/character_ammunition.sql` and `SynchronizeWeaponCatalog`, together with
the Weapons **0.28.0** catalog/defaults and Shops **0.6.0** baskets. Publish the paired tested releases before
merging/deploying this recipe change: Inventory `releases/latest` must provide
the updated package.
Weapons and its declared dependencies are already downloaded and started in the
required order. No development commands, ammunition grants or manual SQL import
are needed for a new install.

The recipe imports the packaged schema after extracting Inventory. On normal
startup, Inventory creates missing ammunition tables and verifies their engines,
columns and primary keys before admitting gameplay. Existing ammunition pools,
revisions and operation receipts remain unchanged. Incompatible schemas stop
readiness; they are not automatically altered or repaired. This recipe remains a
clean-install bootstrap, not an upgrade script to run over an existing server.

Run recipe contract checks with `python -m unittest discover -s tests`.

Current Weapons/Inventory utility features default on; do not add redundant
utility/Lasso/Binoculars/Camera/Lantern/Metal Detector/Fishing Rod enable convars
to server.cfg. Explicit replicated0 remains an operator opt-out. Current catalog
throwables use loose ammunition and character quantities, not purchased serialized
carriers; no extra SQL import or recipe enable switch is needed for their runtime
admission. Deploy matching resource versions together.

Native firearms and the five supported melee weapons are seeded with usable=0; equipment uses the native Weapons coordinator. Existing installations receive the corresponding definition-only update through Inventory startup; do not reimport seed.sql over a running database for this change.
