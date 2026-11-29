"""Current hybrid transcription gates; these do not certify DDO mechanics."""
import copy
import unittest
import json
from unittest.mock import patch
from pathlib import Path
from hybrid_loadout import ROOT, SOURCE
from wisdom_loadout import load
from hybrid_loadout import validate, render_filigrees, render_recipe, limits

class HybridRecipeTests(unittest.TestCase):
    def test_current_structure(self):
        self.assertEqual(validate(load()), dict(items=13, artifacts=1, sockets=34, occupied=34, certified_mechanics=False))
    def test_changed_recipe_is_rejected(self):
        for mutation in ('level','craft','augment','total','artifact','slot','duplicate','event'):
            d=copy.deepcopy(load())
            if mutation=='level':d['items'][0]['filled_ml']=35
            if mutation=='craft':d['items'][0]['crafts']=[]
            if mutation=='augment':d['items'][0]['sockets']=[]
            if mutation=='total':d['reported_totals']['Ranged Power']=49
            if mutation=='artifact':d['items'][0]['minor_artifact']=True
            if mutation=='slot':d['items'][0]['slot']='Ring'
            if mutation=='duplicate':d['items'][0]['id']=d['items'][1]['id']
            if mutation=='event':d['items'][0]['id']='Unselected event item'
            with self.subTest(mutation=mutation),self.assertRaises(ValueError):validate(d)
    def test_no_quiver_or_augment_set_credit(self):
        for key,value in [('quiver','Epic Quiver'),('augment_sets',['Quickblade'])]:
            d=copy.deepcopy(load());d[key]=value
            with self.assertRaises(ValueError):validate(d)
    def test_separate_filigree_boundary(self):
        text=render_filigrees(load())
        self.assertIn('excluded from the gear totals',text)
        self.assertIn('210,000',text)
        self.assertIn('Long Shadow’s two bonus imbue dice',text)
        self.assertIn('gear-only four imbue dice',text)
        self.assertNotIn('two sneak dice',text)
    def test_duplicate_filigree_is_rejected(self):
        d=load();source=json.loads((ROOT/SOURCE).read_text())
        rows=[r for r in source['catalog_rows'] if r['category']=='Filigree']
        rows[1]['component']=rows[0]['component']
        with patch.object(Path,'read_text',return_value=json.dumps(source)):
            with self.assertRaises(ValueError):render_filigrees(d)
    def test_alignment_and_source_scope_visible(self):
        text=render_recipe(load())+limits(load())
        for required in ['one negative level','no quiver','not been verified in game','procurement','Permanent']:
            self.assertIn(required,text)

if __name__=='__main__':unittest.main()
