"""Executed Lua + a native-shaped registration model, never a PZ load test."""
import re
import sys
import unittest
from pathlib import Path
from lupa import LuaRuntime
from lua_test_helpers import lua_data
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from prepare_workshop import runtime_files
from audit_vanilla_recipes import blocks
LUA=ROOT/'prototypes/cohesive/42/media/lua'
MODULE=LUA/'shared/B47_ConstructionSpriteOwnership.lua'
REPORTED=('fixtures_doors_fences_01_114','fencing_01_120',
          'fencing_01_5','fencing_01_1')


def definitions():
    result={}
    for name,path in runtime_files().items():
        if not name.startswith('media/scripts/') or path.suffix!='.txt': continue
        for entity,body in blocks(path.read_text(encoding='utf-8-sig'),'entity'):
            if not entity.startswith('B47_'): continue
            components=dict(blocks(body,'component'))
            sprite=components['SpriteConfig']
            tiles=list(dict.fromkeys(tile for row in re.findall(r'\brow\s*=\s*([^,]+),',sprite)
                                     for tile in row.split()))
            result[entity]={'tiles':tiles,'faces':sprite,'recipe':components['CraftRecipe']}
    return result


FAKE='''
function require() end
ComponentType={SpriteConfig=1}
callbacks={}
Events={OnInitWorld={Add=function(fn) callbacks[#callbacks+1]=fn end}}
function list(values)
 return {values=values,size=function() return #values end,
 get=function(self,i) return values[i+1] end,
 clear=function() for i=#values,1,-1 do values[i]=nil end end}
end
entities={}; byName={}; assets={}
function addEntity(name,data,foreign)
 local names={}; for _,tile in ipairs(data.tiles) do names[#names+1]=tile; assets[tile]=true end
 local claims=list(names)
 local config={tiles=data.tiles,faces=data.faces,valid=true,
 getAllTileNames=function() return claims end}
 local entity={name=name,config=config,recipe=data.recipe,foreign=foreign,
 getName=function(self) return self.name end,
 getComponentScriptFor=function(self) return self.config end}
 entities[#entities+1]=entity; byName[name]=entity
 return entity
end
function loadDefinitions(data)
 for name,entry in pairs(data) do addEntity(name,entry,false) end
end
ScriptManager={instance={getAllGameEntities=function() return list(entities) end}}
function emitInitWorld() for _,fn in ipairs(callbacks) do fn() end end
-- Only the verified native phase behavior is modeled: validate real face
-- sprites, construct ObjectInfo from faces, then claim global map-tile names.
function nativeRegister()
 infos={}; owners={}; loadErrors={}
 for _,entity in ipairs(entities) do
  local config=entity.config
  if config then
   local valid=config.valid
   for _,tile in ipairs(config.tiles) do
    if not assets[tile] then valid=false end
   end
   if not valid then
    loadErrors[#loadErrors+1]='Invalid face or missing sprite: '..entity.name
   else
    local names=config:getAllTileNames()
    infos[entity.name]={faces=config.faces,tiles=config.tiles,recipe=entity.recipe,
     defaultIcon=names:size()>0 and names:get(0) or nil}
    for i=0,names:size()-1 do
     local tile=names:get(i)
     if owners[tile] then
      loadErrors[#loadErrors+1]='Duplicate sprite: '..tile
      break
     end
     owners[tile]=entity.name
    end
   end
  end
 end
 return #loadErrors
end
function foreignFirst()
 local sorted={}
 for _,e in ipairs(entities) do if e.foreign then sorted[#sorted+1]=e end end
 for _,e in ipairs(entities) do if not e.foreign then sorted[#sorted+1]=e end end
 entities=sorted
end
'''


class SpriteRegistration(unittest.TestCase):
    def setUp(self):
        self.data=definitions()
        self.lua=LuaRuntime(unpack_returned_tuples=True)
        self.lua.execute(FAKE)
        for name in ('B47_ExpandedCatalog','B47_CohesiveModel'):
            self.lua.execute((LUA/'shared'/f'{name}.lua').read_text(encoding='utf-8'))
        self.lua.execute('loadDefinitions('+lua_data(self.data)+')')

    def install(self):
        # Absence represents the current released version's unmodified phase.
        if MODULE.is_file(): self.lua.execute(MODULE.read_text(encoding='utf-8'))

    def foreign(self):
        for i,tile in enumerate(REPORTED):
            self.lua.execute('local name,tile=...; addEntity(name,{tiles={tile},faces="foreign",recipe="foreign"},true)',
                             f'ForeignFixture{i}',tile)

    def test_source_contains_all_four_reported_sprite_claims(self):
        self.assertEqual(len(self.data),47)
        for tile in REPORTED:
            self.assertTrue(any(tile in d['tiles'] for d in self.data.values()),tile)

    def test_reported_overlap_is_reproduced_before_the_hook(self):
        self.foreign()
        self.assertEqual(self.lua.eval('nativeRegister()'),4)

    def test_both_registration_orders_keep_all_recipes_without_collisions(self):
        self.foreign(); self.install()
        for foreign_first in (False,True):
            if foreign_first: self.lua.execute('foreignFirst()')
            self.lua.execute('emitInitWorld()')
            self.assertEqual(self.lua.eval('nativeRegister()'),0)
            for name,data in self.data.items():
                self.assertEqual(self.lua.eval('infos[...].recipe',name),data['recipe'])
                self.assertEqual(self.lua.eval('infos[...].faces',name),data['faces'])
            for i,tile in enumerate(REPORTED):
                self.assertEqual(self.lua.eval('owners[...]',tile),f'ForeignFixture{i}')

    def test_standalone_keeps_all_faces_and_withdraws_only_map_tile_claims(self):
        self.install(); self.lua.execute('emitInitWorld()')
        self.assertEqual(self.lua.eval('nativeRegister()'),0)
        for name,data in self.data.items():
            self.assertEqual(self.lua.eval('byName[...].config:getAllTileNames():size()',name),0)
            self.assertEqual(self.lua.eval('infos[...].faces',name),data['faces'])
            self.assertEqual(self.lua.eval('#infos[...].tiles',name),len(data['tiles']))

    def test_unrelated_conflicts_and_similarly_prefixed_names_are_not_hidden(self):
        self.lua.execute("addEntity('B47_NotOwned',{tiles={'unrelated_tile'},faces='f',recipe='a'},true); addEntity('OtherMod',{tiles={'unrelated_tile'},faces='g',recipe='b'},true)")
        self.install(); self.lua.execute('emitInitWorld()')
        self.assertEqual(self.lua.eval('nativeRegister()'),1)
        self.assertEqual(self.lua.eval("byName.B47_NotOwned.config:getAllTileNames():size()"),1)

    def test_native_missing_sprite_validation_remains_active(self):
        self.install(); self.lua.execute('emitInitWorld()')
        self.lua.execute("byName.B47_WhitePicket_PlainSection.config.tiles[1]='missing_sprite'")
        self.assertEqual(self.lua.eval('nativeRegister()'),1)
        self.assertNotIn('Duplicate',self.lua.eval('loadErrors[1]'))

    def test_native_invalid_configuration_still_reports_an_error(self):
        self.install(); self.lua.execute('emitInitWorld(); byName.B47_WhitePicket_PlainSection.config.valid=false')
        self.assertEqual(self.lua.eval('nativeRegister()'),1)

    def test_handler_install_and_repeated_world_initialization_are_idempotent(self):
        self.foreign(); self.install(); self.install()
        self.assertEqual(self.lua.eval('#callbacks'),1)
        for _ in range(3):
            self.lua.execute('emitInitWorld()')
            self.assertEqual(self.lua.eval('nativeRegister()'),0)

    def test_same_shared_hook_runs_for_client_and_server_metadata(self):
        self.foreign(); self.install()
        for client,server in ((False,False),(True,False),(False,True)):
            self.lua.execute('''
for _,entity in ipairs(entities) do
 local names=entity.config:getAllTileNames()
 names:clear()
 for _,tile in ipairs(entity.config.tiles) do names.values[#names.values+1]=tile end
end
''')
            self.lua.execute('local value=...; isClient=function() return value end',client)
            self.lua.execute('local value=...; isServer=function() return value end',server)
            self.lua.execute('emitInitWorld()')
            self.assertEqual(self.lua.eval('nativeRegister()'),0)

    def test_every_recipe_retains_an_explicit_style_icon(self):
        styles={}; bindings={}
        for name,path in runtime_files().items():
            if not name.startswith('media/scripts/') or path.suffix!='.txt':continue
            for entity,body in blocks(path.read_text(encoding='utf-8-sig'),'entity'):
                if entity.startswith('B47_'):
                    components=dict(blocks(body,'component'))
                    bindings[entity]=re.search(r'entityStyle\s*=\s*(\w+)',components['UiConfig'])[1]
                else:
                    icon=re.search(r'\bIcon\s*=\s*([^,\s]+)',body)
                    if icon:styles[entity]=icon[1]
        for name in self.data:
            with self.subTest(recipe=name):self.assertTrue(styles[bindings[name]])


if __name__=='__main__': unittest.main()
