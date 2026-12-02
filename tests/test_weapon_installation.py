"""Recipe-only contracts; no database, server credentials or network required."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class WeaponInstallation(unittest.TestCase):
    def test_current_weapons_catalog_import_and_quantity_settings(self):
        recipe=(ROOT / 'recipe.yaml').read_text()
        path='./resources/[feather]/feather-weapons/sql/install_items.sql'
        self.assertEqual(recipe.count('file: '+path),1)
        self.assertGreater(recipe.index('file: '+path),recipe.index('file: ./resources/[feather]/feather-inventory/database/character_ammunition.sql'))
        cfg=(ROOT / 'server.cfg').read_text()
        for name in ('feather_throwable_quantities','feather_regular_arrows','feather_throwing_knife_quantities','feather_special_arrows','feather_poison_knives'):
            self.assertNotIn('setr '+name+' ',cfg,'supported features default on in Weapons and Inventory')

    def test_tomahawk_is_an_actual_unit_without_generic_use(self):
        seed=(ROOT / 'database/seed.sql').read_text(encoding='utf-8')
        row=next(line for line in seed.splitlines() if "('weapon_thrown_tomahawk'," in line)
        self.assertIn(", 0, 3, 'item_weapon', 'unique')",row)
        self.assertIn('A standard throwing tomahawk.',row)
        self.assertNotIn('carrier',row)
    def test_melee_seed_has_no_generic_use(self):
        seed=(ROOT / 'database/seed.sql').read_text(encoding='utf-8')
        for name in ('knife','machete','hammer','cleaver','hatchet'):
            row=next(line for line in seed.splitlines() if "('weapon_melee_"+name+"'," in line)
            self.assertIn(", 0, 3, 'item_weapon', 'unique')", row)

    def test_firearm_seed_has_no_generic_use(self):
        seed=(ROOT / 'database/seed.sql').read_text(encoding='utf-8')
        rows=[line for line in seed.splitlines() if re.search(r"\('weapon_(?:revolver|pistol|repeater|rifle|sniperrifle|shotgun)_",line)]
        self.assertEqual(len(rows),24)
        for row in rows:self.assertIn(", 0, 3, 'item_weapon', 'unique')",row)

    def test_inventory_schema_import_follows_runtime_extraction(self):
        recipe = (ROOT / 'recipe.yaml').read_text(encoding='utf-8')
        tasks = re.split(r'(?m)^  - action: ', recipe)[1:]
        extract = next(i for i, task in enumerate(tasks) if task.startswith('unzip\n')
                       and 'dest: ./resources/[feather]/feather-inventory\n' in task)
        imports = [(i, task) for i, task in enumerate(tasks) if task.startswith('query_database\n')
                   and 'file: ./resources/[feather]/feather-inventory/database/character_ammunition.sql' in task]
        self.assertEqual(len(imports), 1)
        self.assertGreater(imports[0][0], extract)
        self.assertNotIn('CREATE TABLE', recipe)
        cleanup = next(i for i, task in enumerate(tasks) if task.startswith('remove_path\n') and 'path: ./temp' in task)
        self.assertLess(imports[0][0], cleanup)

    def test_runtime_dependencies_start_before_weapons(self):
        names = re.findall(r'^ensure (\S+)', (ROOT / 'server.cfg').read_text(), re.M)
        for dependency in ('feather-mysql', 'feather-core', 'feather-character', 'feather-medical',
                           'feather-inventory', 'feather-menu-v2'):
            self.assertIn(dependency, names)
            self.assertLess(names.index(dependency), names.index('feather-weapons'))

    def test_recipe_does_not_fork_ammunition_ddl(self):
        migration = (ROOT / 'database/migration.sql').read_text()
        self.assertNotIn('CREATE TABLE IF NOT EXISTS feather_character_ammunition', migration)
        self.assertNotIn('CREATE TABLE IF NOT EXISTS feather_ammunition_operations', migration)
        self.assertIn('0.20.0', (ROOT / 'README.md').read_text())
        self.assertIn('SynchronizeWeaponCatalog', (ROOT / 'README.md').read_text())

if __name__ == '__main__':
    unittest.main()
