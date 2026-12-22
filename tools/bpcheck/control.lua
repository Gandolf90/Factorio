-- Baut jede Blaupause aus tests.lua auf einer eigenen Fläche, belebt die Geister,
-- simuliert kurz und meldet Fehler per print("BPCHECK ...").
local tests = require("tests")
local runs = {}
local SIM = 9000

local function out(...) print("BPCHECK", ...) end

local function lab_surface(name)
  local s = game.create_surface(name, {width=320, height=320, default_enable_all_autoplace_controls=false,
    autoplace_settings={tile={settings={["lab-dark-1"]={}}}, entity={settings={}}, decorative={settings={}}}})
  s.request_to_generate_chunks({0,0}, 5); s.force_generate_chunk_requests()
  s.always_day = true
  return s
end

local function stack_for(str)
  local inv = game.create_inventory(1)
  local st = inv[1]
  assert(st.import_stack(str) == 0, "import failed")
  return inv, st
end

local function build(s, st, pos)
  return st.build_blueprint{surface=s, force="player", position=pos, build_mode=defines.build_mode.forced, skip_fog_of_war=false}
end

-- Versatz Blueprint->Welt über eine eindeutige Entität bestimmen
local function offset_of(t, ghosts)
  local mx, my
  for _,g in pairs(ghosts) do
    if g.valid and g.name == "entity-ghost" and g.ghost_name == t.anchor.name then
      mx = math.min(mx or 1e9, g.position.x); my = math.min(my or 1e9, g.position.y)
    end
  end
  if mx then return {x=mx - t.anchor.x, y=my - t.anchor.y} end
end

local function setup(i, t)
  local r = {t=t, ok=true}
  runs[i] = r
  local s
  if t.platform then
    local p = game.forces.player.create_space_platform{name="t"..i, planet="nauvis", starter_pack="space-platform-starter-pack"}
    p.apply_starter_pack()
    p.paused = false
    s = p.surface
    r.platform = p
  else
    s = lab_surface("t"..i)
    if t.planet then
      for k,v in pairs(prototypes.space_location[t.planet].surface_properties) do s.set_property(k, v) end
    end
  end
  r.s = s
  local inv, st = stack_for(t.str)
  local pos = t.platform and {0,0} or {0,0}
  local ghosts = build(s, st, pos)
  if t.platform then out(t.name, "Plattform", tostring(s and s.name), "Geister", #ghosts, "hub", serpent.line(r.platform.hub and r.platform.hub.position)) end
  local off = offset_of(t, ghosts)
  if not off then out(t.name, "FEHLER kein Anker gebaut, Geister:", #ghosts) r.ok=false return end
  -- Vorbereitungen, die vor dem Bauen nötig sind (Wasser, Erz) -> neu bauen
  if t.pre_tiles or t.ore then
    for _,g in pairs(ghosts) do if g.valid then g.destroy() end end
    if t.pre_tiles then
      local tl = {}
      for _,p in pairs(t.pre_tiles) do tl[#tl+1] = {name=p[3], position={p[1]+off.x, p[2]+off.y}} end
      s.set_tiles(tl)
    end
    if t.ore then
      local a = t.ore
      for x=a[1],a[3] do for y=a[2],a[4] do
        s.create_entity{name=a[5], position={x+off.x+0.5, y+off.y+0.5}, amount=100000}
      end end
    end
    ghosts = build(s, st, pos)
    off = offset_of(t, ghosts)
  end
  r.off = off
  -- Fundament-Geister zuerst
  local tl = {}
  for _,g in pairs(s.find_entities_filtered{name="tile-ghost"}) do tl[#tl+1] = {name=g.ghost_name, position=g.position} end
  if #tl > 0 then
    s.set_tiles(tl)
    build(s, st, pos)  -- zweites Einfügen: Gebäude, die echtes Fundament brauchen (Asteroidensammler)
  end
  local n = 0
  for _,g in pairs(s.find_entities_filtered{name="entity-ghost"}) do
    if not g.valid then
    elseif g.ghost_type ~= "space-platform-hub" then
      local _, e = g.revive{raise_revive=false}
      if e then n = n + 1 else out(t.name, "FEHLER nicht belebbar:", g.ghost_name, serpent.line(g.position)) r.ok=false end
    else g.destroy() end
  end
  local want = t.count
  if n ~= want then
    out(t.name, "FEHLER gebaut", n, "von", want) r.ok=false
    for nm,c in pairs(t.counts) do
      local have = s.count_entities_filtered{name=nm}
      if have ~= c then out(t.name, "  fehlt:", nm, have, "von", c) end
    end
  end
  local rest = s.count_entities_filtered{name="entity-ghost"}
  if rest > 0 then out(t.name, "FEHLER Geister übrig", rest) r.ok=false end
  inv.destroy()
  -- Strom von außen
  if t.power then
    local poles = s.find_entities_filtered{type="electric-pole"}
    local done = false
    for _,p in pairs(poles) do
      if done then break end
      for dx=-8,8 do for dy=-8,8 do
        if not done then
          local pp = {p.position.x+dx, p.position.y+dy}
          if s.can_place_entity{name="electric-energy-interface", position=pp, force="player"} then
            local ei = s.create_entity{name="electric-energy-interface", position=pp, force="player"}
            if ei.is_connected_to_electric_network() then done = true else ei.destroy() end
          end
        end
      end end
    end
    if not done then out(t.name, "WARN kein Platz für Testeinspeisung") end
  end
  -- Simulation vorbereiten
  local f = t.sim
  if f == "steam" then
    for _,e in pairs(s.find_entities_filtered{type={"boiler","inserter"}}) do e.insert{name="coal", count=20} end
  elseif f == "smelter" then
    r.lines = {}
  elseif f == "hub" then
    local hub = s.find_entities_filtered{type="space-platform-hub"}[1]
    for _,it in pairs(t.hub_items or {}) do hub.insert{name=it[1], count=it[2]} end
  end
  if t.train then
    local tr = t.train
    local x, y = tr.x + off.x, tr.y + off.y
    local best
    for _,rl in pairs(s.find_entities_filtered{type="straight-rail", position={x, y}, radius=3}) do
      if not best or rl.position.y > best.position.y then best = rl end
    end
    x, y = best.position.x, best.position.y
    -- Gleis Richtung Süden verlängern und Zug dort hinstellen
    for k=1,40 do s.create_entity{name="straight-rail", position={x, y + 2*k}, direction=0, force="player"} end
    local cars = {}
    local base = y + 2*40 - 3 - 7*(tr.cars + tr.locos)
    for k=0,tr.locos+tr.cars-1 do
      local nm = (k < tr.locos) and "locomotive" or "cargo-wagon"
      if tr.back_loco and k == tr.locos+tr.cars-1 then nm = "locomotive" end
      local c = s.create_entity{name=nm, position={x, base + 7*k}, orientation=(tr.back_loco and k==tr.locos+tr.cars-1) and 0.5 or 0, force="player"}
      if not c then out(t.name, "FEHLER Wagen", k) r.ok=false return end
      cars[#cars+1] = c
    end
    cars[1].insert{name="coal", count=50}
    if t.unload then for _,c in pairs(cars) do if c.name=="cargo-wagon" then c.insert{name="iron-plate", count=4000} end end end
    local train = cars[1].train
    out(t.name, "Zug Wagen", #train.carriages, "Schienen", s.count_entities_filtered{type="straight-rail"})
    train.schedule = {current=1, records={{station=tr.station, wait_conditions={{type="time", ticks=100000}}}}}
    train.manual_mode = false
    r.train = train
    if t.load then
      for _,c in pairs(s.find_entities_filtered{type="container"}) do c.insert{name="iron-plate", count=1600} end
    end
  end
end

local function step(i, r, tick)
  local t = r.t
  if t.feeds and r.ok then
    if not r.feedents then
      r.feedents = {}
      for _,f in ipairs(t.feeds) do
        local pos = {f[2] + r.off.x, f[3] + r.off.y}
        local e
        if f[1] == "belt" then e = r.s.find_entities_filtered{type="transport-belt", position=pos}[1]
        else e = r.s.find_entities_filtered{type={"pipe","pipe-to-ground"}, position=pos}[1] end
        if not e then out(t.name, "FEHLER Einspeisepunkt fehlt", f[1], f[2], f[3]) r.ok = false end
        r.feedents[#r.feedents+1] = {f, e}
      end
    end
    for _,fe in pairs(r.feedents) do
      local f, e = fe[1], fe[2]
      if e and e.valid then
        if f[1] == "belt" then
          for li,nm in pairs({[defines.transport_line.left_line]=f[4], [defines.transport_line.right_line]=f[5]}) do
            if nm and nm ~= "" then
              local l = e.get_transport_line(li)
              if l.can_insert_at_back() then l.insert_at_back({name=nm}) end
            end
          end
        elseif f[4] and f[4] ~= "" then
          e.insert_fluid{name=f[4], amount=200}
        end
      end
    end
  end
  if t.sim == "smelter" and r.ok then
    for _,b in pairs(r.s.find_entities_filtered{type="transport-belt"}) do
      if math.abs(b.position.x - (t.in_x + r.off.x)) < 0.01 and math.abs(b.position.y - (t.in_y + r.off.y)) < 0.01 then
        local l1, l2 = b.get_transport_line(1), b.get_transport_line(2)
        if l1.can_insert_at_back() then l1.insert_at_back({name=t.lane1}) end
        if l2.can_insert_at_back() then l2.insert_at_back({name=t.lane2}) end
      end
    end
  end
end

local function report(i, r)
  local t, s = r.t, r.s
  if not r.ok then out(t.name, "ERGEBNIS FEHLER") return end
  local bad = {}
  for _,e in pairs(s.find_entities_filtered{force="player"}) do
    if e.status == defines.entity_status.no_power or e.status == defines.entity_status.low_power then
      bad[e.name] = (bad[e.name] or 0) + 1
    end
  end
  for n,c in pairs(bad) do out(t.name, "FEHLER ohne/zu wenig Strom:", n, c) r.ok=false end
  if t.sim == "solar" then
    local acc, nets = 0, {}
    for _,a in pairs(s.find_entities_filtered{name="accumulator"}) do acc = acc + a.energy; nets[a.electric_network_id or -1] = true end
    for _,p in pairs(s.find_entities_filtered{name="solar-panel"}) do nets[p.electric_network_id or -1] = true end
    local n = 0; for k in pairs(nets) do n = n + 1 end
    out(t.name, "Solar: Akku-Energie MJ", math.floor(acc / 1e6), "Netze", n)
    if acc <= 0 or n ~= 1 or nets[-1] then r.ok = false end
  elseif t.sim == "craft" then
    local idle, total, done = {}, 0, 0
    for _,m in pairs(s.find_entities_filtered{type={"assembling-machine","furnace"}}) do
      total = total + 1
      done = done + m.products_finished
      if m.products_finished == 0 then
        local rc = m.get_recipe() and m.get_recipe().name or "?"
        idle[rc] = (idle[rc] or 0) + 1
      end
    end
    out(t.name, "Fertigung: Maschinen", total, "Produkte", done)
    for rc,c in pairs(idle) do out(t.name, "FEHLER untätig:", rc, c) r.ok = false end
    if t.out_fluid then
      local amt = 0
      for _,p in pairs(s.find_entities_filtered{type={"pipe","pipe-to-ground"}}) do amt = amt + p.get_fluid_count(t.out_fluid) end
      out(t.name, "Ausgabe", t.out_fluid, math.floor(amt))
      if amt < 1 then r.ok = false end
    end
  elseif t.sim == "smelter" then
    local done, idle = 0, 0
    for _,f in pairs(s.find_entities_filtered{type="furnace"}) do
      done = done + f.products_finished
      if f.products_finished == 0 then idle = idle + 1 end
    end
    local onbelt = 0
    for _,b in pairs(s.find_entities_filtered{type="transport-belt"}) do onbelt = onbelt + b.get_item_count(t.product) end
    out(t.name, "Schmelze: Platten", done, "untätige Öfen", idle, "auf Band", onbelt)
    if idle > 0 or onbelt == 0 then r.ok = false end
  elseif t.sim == "mine" then
    local ore, idle = 0, 0
    for _,b in pairs(s.find_entities_filtered{type="transport-belt"}) do ore = ore + b.get_item_count(t.product) end
    for _,d in pairs(s.find_entities_filtered{type="mining-drill"}) do if d.status ~= defines.entity_status.working and d.status ~= defines.entity_status.waiting_for_space_in_destination then idle = idle + 1 end end
    out(t.name, "Bergbau: Erz auf Band", ore, "Bohrer nicht aktiv", idle)
    if ore == 0 or idle > 0 then r.ok = false end
  elseif t.sim == "steam" then
    local engines = s.find_entities_filtered{name="steam-engine"}
    local work = 0
    for _,e in pairs(engines) do if e.status == defines.entity_status.working or e.fluidbox[1] and e.fluidbox[1].amount > 0 then work = work + 1 end end
    out(t.name, "Dampf: Maschinen mit Dampf", work, "von", #engines)
    if work < #engines then r.ok = false end
  elseif t.sim == "hub" then
    local hub = s.find_entities_filtered{type="space-platform-hub"}[1]
    local inv = hub.get_inventory(defines.inventory.hub_main)
    local all = {}
    for _,c in pairs(inv.get_contents()) do all[#all+1] = c.name .. "=" .. c.count end
    for _,m in pairs(s.find_entities_filtered{type={"assembling-machine","furnace","inserter","ammo-turret"}}) do
      local st; for a,v in pairs(defines.entity_status) do if v == m.status then st = a end end
      local rc = (m.type ~= "inserter" and m.type ~= "ammo-turret" and m.get_recipe and m.get_recipe()) and m.get_recipe().name or ""
      local held = m.type == "inserter" and m.held_stack.valid_for_read and m.held_stack.name or ""
      if t.verbose then out(t.name, "  M", m.name, serpent.line(m.position), m.direction, rc, st, held) end
    end
    local ps = game.forces.player.get_item_production_statistics(s)
    local st = {}
    for k,v in pairs(ps.input_counts) do st[#st+1] = k .. "+" .. v end
    for k,v in pairs(ps.output_counts) do st[#st+1] = k .. "-" .. v end
    if t.verbose then
      for _,bl in pairs(s.find_entities_filtered{type="transport-belt"}) do
        if bl.position.y < -15 and bl.position.x < -8 then
          out(t.name, "  B", serpent.line(bl.position), serpent.line(bl.get_transport_line(1).get_contents()), serpent.line(bl.get_transport_line(2).get_contents()))
        end
      end
    end
    out(t.name, "Statistik:", table.concat(st, " "))
    out(t.name, "Hub-Inhalt:", table.concat(all, " "), "paused", tostring(r.platform.paused))
    for _,it in pairs(t.expect or {}) do
      local c = inv.get_item_count(it)
      out(t.name, "Hub:", it, c)
      if c == 0 then r.ok = false end
    end
    for _,th in pairs(s.find_entities_filtered{name="thruster"}) do
      local fc = th.get_fluid_contents()
      local a, b = 0, 0
      for _,f in pairs(fc) do
        if type(f) == "table" then
          if f.name == "thruster-fuel" then a = f.amount elseif f.name == "thruster-oxidizer" then b = f.amount end
        end
      end
      if fc["thruster-fuel"] then a = fc["thruster-fuel"] end
      if fc["thruster-oxidizer"] then b = fc["thruster-oxidizer"] end
      out(t.name, "Triebwerk", serpent.line(th.position), "Treibstoff", math.floor(a), "Oxidator", math.floor(b))
      if a < 1 or b < 1 then r.ok = false end
    end
    for _,tu in pairs(s.find_entities_filtered{type="ammo-turret"}) do
      if tu.get_item_count() == 0 then out(t.name, "FEHLER Turm ohne Munition", serpent.line(tu.position)) r.ok=false end
    end
  end
  if r.train then
    local tr = r.train
    local sn = tr.state
    for k,v in pairs(defines.train_state) do if v == tr.state then sn = k end end
    out(t.name, "Zug: Status", sn, serpent.line(tr.front_stock.position), "an Station", tr.station and tr.station.backer_name or "-")
    if tr.state ~= defines.train_state.wait_station then r.ok = false end
    if t.load then
      local c = 0
      for _,w in pairs(tr.cargo_wagons) do c = c + w.get_item_count("iron-plate") end
      out(t.name, "Zug geladen:", c)
      if c == 0 then r.ok = false end
    end
    if t.unload then
      local c = 0
      for _,ch in pairs(s.find_entities_filtered{type="container"}) do c = c + ch.get_item_count("iron-plate") end
      out(t.name, "Entladen in Kisten:", c)
      if c == 0 then r.ok = false end
    end
  end
  out(t.name, r.ok and "ERGEBNIS OK" or "ERGEBNIS FEHLER")
end

script.on_event(defines.events.on_tick, function(e)
  if e.tick == 1 then
    game.forces.player.research_all_technologies()
    for i,t in ipairs(tests) do
      local ok, err = pcall(setup, i, t)
      if not ok then out(t.name, "FEHLER Lua", err) runs[i] = {t=t, ok=false, s=nil} end
    end
  elseif e.tick > 1 and e.tick < SIM then
    for i,r in pairs(runs) do if r.s then step(i, r, e.tick) end end
  elseif e.tick == SIM then
    for i,r in pairs(runs) do
      if r.s then local ok, err = pcall(report, i, r); if not ok then out(r.t.name, "FEHLER Lua", err) end
      else out(r.t.name, "ERGEBNIS FEHLER") end
    end
    out("FERTIG")
  end
end)
