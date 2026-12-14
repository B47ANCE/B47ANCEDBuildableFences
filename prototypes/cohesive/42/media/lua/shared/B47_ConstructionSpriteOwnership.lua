-- B47ANCE'd Buildable Fences v1.1.0-dev.21
-- These are paid construction definitions, not automatic map-tile entities.
require "B47_CohesiveModel"
if B47ConstructionSpriteOwnershipInstalled then return end

local owned={}
for _,family in ipairs(B47Cohesive.families) do
    for _,name in ipairs(family) do owned[name]=true end
end
owned[B47Cohesive.gateName]=true

local function releaseMapTileClaims()
    local entities=ScriptManager.instance:getAllGameEntities()
    for i=0,entities:size()-1 do
        local entity=entities:get(i)
        if owned[entity:getName()] then
            local config=entity:getComponentScriptFor(ComponentType.SpriteConfig)
            if config then
                -- This index assigns vanilla map sprites to one entity script.
                -- Faces remain intact: native parsing still validates every
                -- tile and constructs each ObjectInfo/recipe independently.
                -- Explicit native construction still attaches our own script.
                config:getAllTileNames():clear()
            end
        end
    end
end

-- Shared metadata initialization on both client and server. This event runs
-- before ScriptManager.PostTileDefinitions / InitScriptsPostTileDef.
Events.OnInitWorld.Add(releaseMapTileClaims)
B47ConstructionSpriteOwnershipInstalled=true
