# Recipe 2.5.1

- Align all 130 Weapons seed display names/descriptions with Weapons 0.28.0.
- Keep utility and quantity defaults in the paired resource code; no redundant
  enable convars or duplicate throwable carrier purchases.
- Requires Inventory 0.20.0, Weapons 0.28.0, Shops 0.6.0 and Menu 2.0.0-alpha.12.

Seven recipe checks pass. Paired development-server acceptance passed; a complete
fresh recipe installation of this exact release batch has not been rerun. Merge
after the paired resource releases are available. This is not an upgrade script.

# Recipe 2.5.0

- Import the current generated Weapons catalog after Inventory's packaged schema.
- Download Weapons' categorized runtime and `configs/` layout with its manifest.
- Use supported ammunition defaults from Weapons/Inventory; remove redundant
  feature-enable convars from the supplied server.cfg.
- Verify catalog import placement, schema extraction and dependency contracts.
- Exclude generated Python bytecode from source control.

Requires released Inventory **0.19.0** and the Weapons **0.27.0** source/layout.
Publish those paired changes before merging this recipe update. Seven offline
recipe tests pass; the catalog SQL and focused paired startup have been tested
on the development server. A full new recipe installation of this exact release
batch has not been rerun. The recipe does not migrate existing servers.
