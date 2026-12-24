-- Baut jede Blaupause aus tests.lua auf einer eigenen Fläche, belebt die Geister,
-- simuliert kurz und meldet Fehler per print("BPCHECK ...").
local tests = require("tests")
local runs = {}
local SIM = 9000

local function out(...) print("BPCHECK", ...) end

local function lab_surface(name)
  local s = game.create_surface(name, {width=640, height=640, default_enable_all_autoplace_controls=false,
    autoplace_settings={tile={settings={["lab-dark-1"]={}}}, entity={settings={}}, decorative={settings={}}}})
  s.request_to_generate_chunks({0,0}, 10); s.force_generate_chunk_requests()
  s.always_day = true
  return s
end

local function stack_for(str, lax)
  local inv = game.create_inventory(1)
  local st = inv[1]
  local rc = st.import_stack(str)   -- 0 ok, -1 ok mit Warnungen, 1 fehlgeschlagen
  assert(rc == 0 or (lax and rc == -1), "import failed " .. rc)
  return inv, st
end

local function realsurf(x) if type(x) == "table" then return x.__real end return x end

local function build(s, st, pos)
  return st.build_blueprint{surface=realsurf(s), force="player", position=pos, build_mode=defines.build_mode.forced, skip_fog_of_war=false}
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


-- Fahrende Züge: Gleis an der Einfahrt nach außen verlängern, Zug(e) draufstellen, Ziel = Ende der verlängerten Ausfahrt
local V = {[0]={0,-1},{1,0},{0,1},{-1,0}}
local function extend(s, x, y, out, n)
  local v = V[out]
  local best
  for _,rl in pairs(s.find_entities_filtered{type="straight-rail", position={x, y}, radius=3}) do
    if not best or rl.position.x*v[1] + rl.position.y*v[2] > best.position.x*v[1] + best.position.y*v[2] then best = rl end
  end
  if not best then return nil end
  local last = best
  for k=1,n do
    last = s.create_entity{name="straight-rail", position={best.position.x + 2*k*v[1], best.position.y + 2*k*v[2]}, direction=(out%2==0) and 0 or 4, force="player"}
  end
  return last
end

local function setup_drives(r, t, s, off)
  r.drives = {}
  if t.fill_tanks then for _,tk in pairs(s.find_entities_filtered{type="storage-tank"}) do tk.insert_fluid{name=t.fill_tanks, amount=25000} end end
  if t.fill_chests then for _,c in pairs(s.find_entities_filtered{type="container"}) do c.insert{name=t.fill_chests, count=1600} end end
  for di,d in ipairs(t.drives) do
    local back = (d.h + 2) % 4
    local far = extend(s, d.x + off.x, d.y + off.y, back, d.ext or 60)
    local goal = d.ox and extend(s, d.ox + off.x, d.oy + off.y, d.oh, d.oext or 30)
    if not far or (d.ox and not goal) then out(t.name, "FEHLER Gleis für Fahrt", di, "nicht gefunden") r.ok=false return end
    local v = V[back]
    local n = (d.locos or 1) + (d.cars or 2)
    local cnt = d.trains or 1
    local g = 0
    local made = {}
    for j=cnt,1,-1 do   -- von hinten nach vorne aufstellen
      local cars = {}
      for k=n-1,0,-1 do
        local dist = 10 + 7*g + 2*(cnt-j) + (d.pos or 0)
        g = g + 1
        local nm = (k < (d.locos or 1)) and "locomotive" or (d.wagon or "cargo-wagon")
        local c = s.create_entity{name=nm, position={far.position.x - v[1]*dist, far.position.y - v[2]*dist}, orientation=d.h/4, force="player"}
        if not c then out(t.name, "FEHLER Wagen", di, j, k) r.ok=false return end
        cars[k+1] = c
        if nm == "locomotive" then c.insert{name="coal", count=50} end
        if d.fill and nm == "fluid-wagon" then c.insert_fluid{name=d.fill, amount=50000} end
        if d.fill and nm == "cargo-wagon" then c.insert{name=d.fill, count=4000} end
      end
      made[j] = cars[1].train
    end
    for j=1,cnt do
      local tr = made[j]
      local rec = d.station and {station=d.station, wait_conditions={{type="time", ticks=100000}}}
                  or {rail=goal, temporary=true, wait_conditions={{type="time", ticks=100000}}}
      tr.schedule = {current=1, records={rec}}
      tr.manual_mode = false
      r.drives[#r.drives+1] = {d=d, train=tr, goal=goal, idx=di}
    end
  end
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
  elseif t.real_planet then   -- echte Planetenoberfläche (Blitzsammler, Einfrieren auf Aquilo), je Test eigene Fläche
    s = game.planets[t.planet].surface or game.planets[t.planet].create_surface()
    local cx = i * 256
    r.center = {cx, 0}
    s.request_to_generate_chunks({cx,0}, 3); s.force_generate_chunk_requests()
    local tl = {}
    for x=cx-90,cx+90 do for y=-90,90 do tl[#tl+1] = {name="lab-dark-1", position={x,y}} end end
    s.set_tiles(tl)
    for _,en in pairs(s.find_entities_filtered{area={{cx-90,-90},{cx+90,90}}}) do if en.type ~= "character" then en.destroy() end end
    local real, area = s, {{cx-120,-120},{cx+120,120}}
    local function scoped(fn) return function(f) f = f or {}; if not f.area and not f.position then f.area = area end; return real[fn](f) end end
    s = setmetatable({__real = real}, {__index = function(_, k)   -- Suchen nur in der eigenen Testfläche
      if k == "find_entities_filtered" or k == "count_entities_filtered" then return scoped(k) end
      return real[k]
    end})
  else
    s = lab_surface("t"..i)
    if t.planet then
      for k,v in pairs(prototypes.space_location[t.planet].surface_properties) do s.set_property(k, v) end
    end
  end
  r.s = s
  local inv, st = stack_for(t.str, t.lax_import)
  local pos = r.center or {0,0}
  local ghosts = build(s, st, pos)
  if t.platform then out(t.name, "Plattform", tostring(s and s.name), "Geister", #ghosts, "hub", serpent.line(r.platform.hub and r.platform.hub.position)) end
  local off = offset_of(t, ghosts)
  if not off then out(t.name, "FEHLER kein Anker gebaut, Geister:", #ghosts) r.ok=false return end
  -- Vorbereitungen, die vor dem Bauen nötig sind (Wasser, Erz) -> neu bauen
  if t.pre_tiles or t.ore or t.res_points then
    for _,g in pairs(ghosts) do if g.valid then g.destroy() end end
    if t.pre_tiles then
      local tl = {}
      for _,p in pairs(t.pre_tiles) do tl[#tl+1] = {name=p[3], position={p[1]+off.x, p[2]+off.y}} end
      s.set_tiles(tl)
    end
    for _,p in pairs(t.res_points or {}) do
      s.create_entity{name=p[3], position={p[1]+off.x, p[2]+off.y}, amount=3000000}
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
      if have ~= c then out(t.name, "  fehlt:", nm, have, "von", c)
        for _,e in pairs(s.find_entities_filtered{name=nm}) do out(t.name, "    vorhanden", serpent.line({e.position.x - off.x, e.position.y - off.y})) end
      end
    end
  end
  -- Modul-Anforderungen (im Spiel bringt sie ein Bot) direkt erfüllen
  for _,px in pairs(s.find_entities_filtered{type="item-request-proxy"}) do
    local tg = px.proxy_target
    if tg and tg.valid then
      for _,rq in pairs(px.item_requests) do
        local inv = tg.get_module_inventory()
        local n = inv and inv.insert{name=rq.name, quality=rq.quality, count=rq.count} or 0
        if n < rq.count then out(t.name, "FEHLER Anforderung nicht erfüllbar:", rq.name, tg.name) r.ok=false end
      end
    end
    px.destroy()
  end
  local rest = s.count_entities_filtered{name="entity-ghost"}
  if rest > 0 then out(t.name, "FEHLER Geister übrig", rest) r.ok=false end
  inv.destroy()
  -- Strom von außen
  if t.power_all then   -- fremde Blaupausen: jede getrennte Mastreihe hängt im Spiel am Fabriknetz
    local covered = {}
    for _,p in pairs(s.find_entities_filtered{type="electric-pole"}) do
      if not covered[p.electric_network_id] then
        for dx=-8,8 do for dy=-8,8 do
          if not covered[p.electric_network_id] then
            local pp = {p.position.x+dx, p.position.y+dy}
            if s.can_place_entity{name="electric-energy-interface", position=pp, force="player"} then
              local ei = s.create_entity{name="electric-energy-interface", position=pp, force="player"}
              if ei.electric_network_id == p.electric_network_id then covered[p.electric_network_id] = true else ei.destroy() end
            end
          end
        end end
      end
    end
  end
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
  elseif f == "robo" then
    local L = t.logistic
    local function at(p, name) return s.create_entity{name=name, position={p[1] + off.x + 0.5, p[2] + off.y + 0.5}, force="player"} end
    local rp = s.find_entities_filtered{name="roboport", position={L.robots[1] + off.x, L.robots[2] + off.y}, radius=1}[1]
    rp.insert{name="logistic-robot", count=10}
    local pv = at(L.provider, "passive-provider-chest"); pv.insert{name=L.item, count=500}
    local rq = at(L.requester, "requester-chest")
    local pt = rq.get_logistic_point(defines.logistic_member_index.logistic_container)
    local sec = pt.add_section()
    sec.set_slot(1, {value={name=L.item, quality="normal"}, min=100})
    r.req = rq
  elseif f == "defense" then
    for _,it in pairs(t.chest_items or {}) do
      for _,c in pairs(s.find_entities_filtered{type="container"}) do c.insert{name=it[1], count=it[2]} end
    end
  elseif f == "nuclear" or f == "fusion" then
    for _,re in pairs(s.find_entities_filtered{type="reactor"}) do re.insert{name="uranium-fuel-cell", count=10} end
    for _,re in pairs(s.find_entities_filtered{type="fusion-reactor"}) do re.insert{name="fusion-power-cell", count=10} end
    for _,h in pairs(s.find_entities_filtered{type={"reactor","heat-pipe","boiler"}}) do h.temperature = 900 end
    local sub = s.find_entities_filtered{type="electric-pole"}[1]
    for dx=-8,8 do for dy=-8,8 do
      if not r.load then
        local pp = {sub.position.x+dx, sub.position.y+dy}
        if s.can_place_entity{name="electric-energy-interface", position=pp, force="player"} then
          local ei = s.create_entity{name="electric-energy-interface", position=pp, force="player"}
          if ei.is_connected_to_electric_network() then r.load = ei else ei.destroy() end
        end
      end
    end end
    local j = t.load_mw * 1e6 / 60
    r.load.power_production = 0; r.load.electric_buffer_size = j * 2; r.load.power_usage = j
    if t.start_mw then   -- kleine Starthilfe von außen
      for dx=-8,8 do for dy=-8,8 do
        if not r.start then
          local pp = {sub.position.x+dx, sub.position.y+dy}
          if s.can_place_entity{name="electric-energy-interface", position=pp, force="player"} then
            local ei = s.create_entity{name="electric-energy-interface", position=pp, force="player"}
            if ei.is_connected_to_electric_network() then r.start = ei else ei.destroy() end
          end
        end
      end end
      local js = t.start_mw * 1e6 / 60
      r.start.power_usage = 0; r.start.electric_buffer_size = js; r.start.power_production = js
    end
  elseif f == "hub" then
    local hub = s.find_entities_filtered{type="space-platform-hub"}[1]
    for _,it in pairs(t.hub_items or {}) do local n = hub.insert{name=it[1], count=it[2]} if t.verbose then out(t.name, "  hub+", it[1], n) end end
  end
  for _,it in pairs(t.insert or {}) do for _,e in pairs(s.find_entities_filtered{name=it[1]}) do e.insert{name=it[2], count=it[3]} end end
  for _,it in pairs(t.fluid_in or {}) do for _,e in pairs(s.find_entities_filtered{name=it[1]}) do e.insert_fluid{name=it[2], amount=it[3]} end end
  if t.preheat then for _,h in pairs(s.find_entities_filtered{type={"heat-pipe","boiler","reactor"}}) do h.temperature = t.preheat end end
  if t.boot_mw then   -- Fremdstrom nur zum Anfahren, wird nach boot_ticks abgebaut
    local sub = s.find_entities_filtered{type="electric-pole"}[1] or {position={x=0, y=0}}   -- Plattformen: ein Netz ohne Masten
    local R = sub.type and 8 or 40
    for dx=-R,R do for dy=-R,R do
      if not r.boot then
        local pp = {sub.position.x+dx, sub.position.y+dy}
        if s.can_place_entity{name="electric-energy-interface", position=pp, force="player"} then
          local ei = s.create_entity{name="electric-energy-interface", position=pp, force="player"}
          if ei.is_connected_to_electric_network() then r.boot = ei else ei.destroy() end
        end
      end
    end end
    local js = t.boot_mw * 1e6 / 60
    r.boot.power_usage = 0; r.boot.electric_buffer_size = js; r.boot.power_production = js
  end
  if t.drives then setup_drives(r, t, s, off) end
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
  if t.enemies and tick == 3000 and r.ok then
    local en = t.enemies
    r.enemies = {}
    for k=1,en.count do
      local p = r.s.find_non_colliding_position(en.name, {en.x + r.off.x + (k % 8) * 2 - 8, en.y + r.off.y - math.floor(k / 8) * 2}, 10, 0.5)
      local u = p and r.s.create_entity{name=en.name, position=p, force="enemy"}
      if u then
        r.enemies[#r.enemies+1] = u
        pcall(function() u.commandable.set_command{type=defines.command.attack_area, destination={en.x + r.off.x, r.off.y + 4}, radius=20, distraction=defines.distraction.by_anything} end)
      end
    end
  end
  if r.boot and r.boot.valid and tick >= (t.boot_ticks or 3000) then r.boot.destroy() end
  if t.sinks and r.ok and tick % 10 == 0 then   -- Ausgänge leeren und mitzählen
    r.sunk = r.sunk or {}
    for k,p in pairs(t.sinks) do
      local bl = r.s.find_entities_filtered{type="transport-belt", position={p[1] + r.off.x, p[2] + r.off.y}}[1]
      if bl then
        r.sunk[k] = r.sunk[k] or {}
        for li=1,2 do
          local l = bl.get_transport_line(li)
          for _,c in pairs(l.get_contents()) do r.sunk[k][c.name] = (r.sunk[k][c.name] or 0) + c.count end
          l.clear()
        end
      end
    end
  end
  if t.verbose and t.planet and r.ok and tick % 900 == 0 then
    local ps = game.forces.player.get_item_production_statistics(realsurf(r.s))
    local fs = game.forces.player.get_fluid_production_statistics(realsurf(r.s))
    local tw = r.s.find_entities_filtered{name="heating-tower"}[1]
    local hx = r.s.find_entities_filtered{name="heat-exchanger"}[1]
    out(t.name, "  T", tick, "Turm", tw and math.floor(tw.temperature), tw and serpent.line(tw.get_fuel_inventory().get_contents()), "Tauscher", hx and math.floor(hx.temperature),
        "made", serpent.line(ps.input_counts), "fl", serpent.line(fs.input_counts))
  end
  if t.feeds and r.ok and (not t.feed_ticks or tick < t.feed_ticks) then
    if not r.feedents then
      r.feedents = {}
      for _,f in ipairs(t.feeds) do
        local pos = {f[2] + r.off.x, f[3] + r.off.y}
        local e
        if f[1] == "belt" then e = r.s.find_entities_filtered{type={"transport-belt","underground-belt"}, position=pos}[1]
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
            local mix = type(nm) == "table" and nm
            if mix then nm = mix[((fe.n or 0) % #mix) + 1] end   -- Mischspur: nach jedem Stück wechseln (nicht nach Tick)
            if nm and nm ~= "" then
              local l = e.get_transport_line(li)
              if l.can_insert_at_back() then l.insert_at_back({name=nm}) if mix then fe.n = (fe.n or 0) + 1 end end
            end
          end
        elseif f[4] and f[4] ~= "" then
          e.insert_fluid{name=f[4], amount=200}
        end
      end
    end
  end
  if t.sim == "smelter" and t.in_x and r.ok then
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
  for _,n in pairs(t.power_ok or {}) do if bad[n] then out(t.name, "Hinweis ohne Strom (erlaubt):", n, bad[n]) bad[n] = nil end end
  for n,c in pairs(bad) do out(t.name, "FEHLER ohne/zu wenig Strom:", n, c) r.ok=false end
  local frozen = {}
  for _,e in pairs(s.find_entities_filtered{force="player"}) do
    if e.frozen then local k = e.name .. "@" .. string.format("%.1f,%.1f", e.position.x - r.off.x, e.position.y - r.off.y); frozen[#frozen+1] = k end
  end
  if #frozen > 0 then out(t.name, "FEHLER eingefroren:", #frozen, table.concat(frozen, " ", 1, math.min(#frozen, 12))) r.ok = false end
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
      local rc0 = m.get_recipe() and m.get_recipe().name or "?"
      if m.products_finished == 0 and not (t.may_idle and t.may_idle[rc0]) then
        local rc = rc0
        local st = m.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
        rc = rc .. "/" .. tostring(st)
        idle[rc] = (idle[rc] or 0) + 1
      end
    end
    out(t.name, "Fertigung: Maschinen", total, "Produkte", done)
    if t.verbose then
      for _,e in pairs(s.find_entities_filtered{type={"reactor","boiler","generator","offshore-pump"}}) do
        local st = e.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
        local fl = {}; local ok, fb = pcall(function() return e.fluidbox end); if ok and fb then for i=1,#fb do local x = fb[i]; if x then fl[#fl+1] = x.name .. "=" .. math.floor(x.amount) .. "@" .. math.floor(x.temperature or 0) end end end; for i=1,0 do local x = e.fluidbox[i]; if x then fl[#fl+1] = x.name .. "=" .. math.floor(x.amount) .. "@" .. math.floor(x.temperature or 0) end end
        out(t.name, "  E", e.name, string.format("%.1f,%.1f", e.position.x - r.off.x, e.position.y - r.off.y), st, (pcall(function() return e.temperature end) and e.temperature) and math.floor(e.temperature) or "", (e.type ~= "generator" and e.type ~= "offshore-pump" and e.get_fuel_inventory()) and serpent.line(e.get_fuel_inventory().get_contents()) or "", table.concat(fl, " "))
      end
    end
    for rc,c in pairs(idle) do out(t.name, "FEHLER untätig:", rc, c) r.ok = false end
    if next(idle) then
      local ins = {}
      for _,i in pairs(r.s.find_entities_filtered{type="inserter"}) do
        local st = i.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
        local key = i.name .. "/" .. tostring(st) .. "@" .. (i.position.y - r.off.y)
        ins[key] = (ins[key] or 0) + 1
      end
      for k,c in pairs(ins) do out(t.name, "  Greifarm", k, c) end
    end
    if t.out_fluid then
      local amt = 0
      for _,p in pairs(s.find_entities_filtered{type={"pipe","pipe-to-ground"}}) do amt = amt + p.get_fluid_count(t.out_fluid) end
      out(t.name, "Ausgabe", t.out_fluid, math.floor(amt))
      if amt < 1 then r.ok = false end
    end
  elseif t.sim == "defense" then
    for _,tu in pairs(s.find_entities_filtered{type={"ammo-turret","artillery-turret"}}) do
      if tu.get_item_count() == 0 then out(t.name, "FEHLER Turm ohne Munition", tu.name, serpent.line(tu.position)) r.ok = false end
    end
    for _,tu in pairs(s.find_entities_filtered{type="fluid-turret"}) do
      if tu.get_fluid_count() < 1 then out(t.name, "FEHLER Flammenwerfer ohne Öl", serpent.line(tu.position)) r.ok = false end
    end
    if r.enemies then
      local alive = 0; for _,u in pairs(r.enemies) do if u.valid then alive = alive + 1 end end
      local lost = {}
      for nm,c in pairs(t.counts) do local have = s.count_entities_filtered{name=nm, force="player"}; if have < c then lost[#lost+1] = nm .. " " .. (c - have) end end
      out(t.name, "Angriff:", #r.enemies, "Beißer, übrig", alive, "verloren:", #lost > 0 and table.concat(lost, ", ") or "nichts")
      local turrets_lost = false
      for _,l in pairs(lost) do if not l:find("wall") then turrets_lost = true end end
      if alive > 0 or turrets_lost or #r.enemies == 0 then r.ok = false end
    end
  elseif t.sim == "quality" then
    local q = {}
    for _,bl in pairs(s.find_entities_filtered{type={"transport-belt","container"}}) do
      local cs = bl.type == "container" and bl.get_inventory(defines.inventory.chest).get_contents() or bl.get_transport_line(1).get_contents()
      if bl.type ~= "container" then for _,c in pairs(bl.get_transport_line(2).get_contents()) do cs[#cs+1] = c end end
      for _,c in pairs(cs) do local qn = type(c.quality) == "string" and c.quality or (c.quality and c.quality.name) or "normal"; if qn ~= "normal" then q[qn] = (q[qn] or 0) + c.count end end
    end
    local rec, asm = 0, 0
    for _,m in pairs(s.find_entities_filtered{type="furnace"}) do rec = rec + m.products_finished end
    for _,m in pairs(s.find_entities_filtered{type="assembling-machine"}) do asm = asm + m.products_finished end
    local t2 = {}; for k,v in pairs(q) do t2[#t2+1] = k .. "=" .. v end
    if t.verbose then
      for _,m in pairs(s.find_entities_filtered{type={"furnace","assembling-machine"}}) do
        local mi = m.get_module_inventory()
        local st = m.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
        out(t.name, "  M", m.name, m.position.x - r.off.x, mi and serpent.line(mi.get_contents()) or "-", m.get_recipe() and m.get_recipe().name, st, m.products_finished)
      end
      for _,bl in pairs(s.find_entities_filtered{type="transport-belt"}) do
        if math.abs(bl.position.y - r.off.y - 1.5) < 0.1 and bl.position.x - r.off.x < 2 then out(t.name, "  B", bl.position.x - r.off.x, serpent.line(bl.get_transport_line(1).get_contents()), serpent.line(bl.get_transport_line(2).get_contents())) end
      end
    end
    out(t.name, "Qualität: Montagen", asm, "Recycler", rec, "bessere Qualität:", table.concat(t2, " "))
    if rec == 0 or asm == 0 or not q.uncommon then r.ok = false end
  elseif t.sim == "fusion" then
    local work, tn = 0, 0
    for _,g in pairs(s.find_entities_filtered{type="fusion-generator"}) do tn = tn + 1; if g.status == defines.entity_status.working then work = work + 1 end end
    local mw = r.load.energy / (t.load_mw * 1e6 / 60) * 100
    local cold, hot = 0, 0
    for _,p in pairs(s.find_entities_filtered{type="pipe"}) do cold = cold + p.get_fluid_count("fluoroketone-cold"); hot = hot + p.get_fluid_count("fluoroketone-hot") end
    out(t.name, "Fusion: Generatoren laufen", work, "von", tn, "Last gedeckt %", math.floor(mw), "Fluorketon kalt/heiß in Rohren", math.floor(cold), math.floor(hot))
    if work < tn or mw < 95 then r.ok = false end
  elseif t.sim == "robo" then
    local nets = {}
    local n = 0
    for _,rp in pairs(s.find_entities_filtered{name="roboport"}) do
      local ln = rp.logistic_network
      local id = ln and ln.network_id or -1
      if not nets[id] then nets[id] = true; n = n + 1 end
    end
    local got = r.req.get_item_count(t.logistic.item)
    out(t.name, "Roboports: Logistiknetze", n, "geliefert per Bot", got)
    if n ~= 1 or nets[-1] or got == 0 then r.ok = false end
  elseif t.sim == "belts" then
    local all, tots = 0, {}
    for k,p in pairs(t.sinks or {}) do
      local tot = 0
      for _,c in pairs(((r.sunk or {})[k]) or {}) do tot = tot + c end
      tots[k] = tot; all = all + tot
    end
    for k,p in pairs(t.sinks or {}) do   -- jeder Ausgang muss mind. 20 % von allem bekommen (ideal 25 %)
      out(t.name, "Ausgang", p[1], "bekommen", tots[k], "von", all, all > 0 and math.floor(100 * tots[k] / all) .. " %" or "")
      if all == 0 or tots[k] < 0.2 * all then r.ok = false end
    end
    for _,eb in pairs(t.expect_belts or {}) do
      local bl = s.find_entities_filtered{type={"transport-belt","underground-belt"}, position={eb[1] + r.off.x, eb[2] + r.off.y}}[1]
      if not bl then out(t.name, "FEHLER kein Band bei", eb[1], eb[2]) r.ok = false
      else
        local own, other = 0, {}
        if eb[4] then   -- Mischung: alle Gegenstände aus eb[4] müssen auf dem Band (und den Bändern davor) liegen
          local seen = {}
          for _,b2 in pairs(s.find_entities_filtered{type="transport-belt", area={{eb[1] + r.off.x - 0.4, eb[2] + r.off.y - 0.4}, {eb[1] + r.off.x + 0.4, eb[2] + r.off.y + eb[3]}}}) do
            for li=1,2 do for _,c in pairs(b2.get_transport_line(li).get_contents()) do seen[c.name] = (seen[c.name] or 0) + c.count end end
          end
          local miss = {}
          for _,it in pairs(eb[4]) do if not seen[it] then miss[#miss+1] = it end end
          out(t.name, "Ausgang", eb[1], serpent.line(seen), #miss > 0 and ("FEHLT: " .. table.concat(miss, ",")) or "")
          if #miss > 0 then r.ok = false end
        else
        for li=1,2 do for _,c in pairs(bl.get_transport_line(li).get_contents()) do
          if c.name == eb[3] then own = own + c.count else other[#other+1] = c.name end
        end end
        out(t.name, "Band", eb[1], eb[2], eb[3], own, #other > 0 and ("FREMD: " .. table.concat(other, ",")) or "")
        if own == 0 or #other > 0 then r.ok = false end
        end
      end
    end
  elseif t.sim == "pump" then
    local amt, idle = 0, 0
    for _,p in pairs(s.find_entities_filtered{type="pipe"}) do amt = amt + p.get_fluid_count(t.product) end
    for _,d in pairs(s.find_entities_filtered{type="mining-drill"}) do
      if d.status ~= defines.entity_status.working and d.status ~= defines.entity_status.waiting_for_space_in_destination then idle = idle + 1 end
    end
    out(t.name, "Pumpen:", t.product, "in Leitung", math.floor(amt), "Pumpen nicht aktiv", idle)
    if amt < 1 or idle > 0 then r.ok = false end
  elseif t.sim == "heat" then
    local tmin = 1e9
    for _,h in pairs(s.find_entities_filtered{type="heat-pipe"}) do tmin = math.min(tmin, h.temperature) end
    out(t.name, "Heizung: kälteste Wärmeleitung °C", math.floor(tmin))
    if tmin < 100 then r.ok = false end
  elseif t.sim == "farm" then
    local plants = s.count_entities_filtered{type="plant"}
    for _,tw in pairs(s.find_entities_filtered{type="agricultural-tower"}) do
      local st = tw.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
      out(t.name, "  Turm", tw.position.x - r.off.x, st, tw.get_item_count())
    end
    out(t.name, "  Boden", s.get_tile(r.off.x + 4, r.off.y - 6).name)
    out(t.name, "Landwirtschaft: gepflanzt", plants)
    if plants == 0 then r.ok = false end
  elseif t.sim == "silo" then
    local parts = 0
    for _,si in pairs(s.find_entities_filtered{type="rocket-silo"}) do parts = parts + si.rocket_parts + si.products_finished end
    out(t.name, "Silo: Raketenteile", parts)
    if parts == 0 then r.ok = false end
  elseif t.sim == "nuclear" then
    local tmin, work, tn = 1e9, 0, 0
    for _,h in pairs(s.find_entities_filtered{type="boiler"}) do tmin = math.min(tmin, h.temperature) end
    for _,tu in pairs(s.find_entities_filtered{type="generator"}) do tn = tn + 1; if tu.status == defines.entity_status.working then work = work + 1 end end
    local rt = {}; for _,re in pairs(s.find_entities_filtered{type="reactor"}) do rt[#rt+1] = math.floor(re.temperature) end
    local mw = r.load.energy / (t.load_mw * 1e6 / 60) * 100
    out(t.name, "Atom: Reaktoren °C", table.concat(rt, "/"), "kältester Tauscher °C", math.floor(tmin), "Turbinen laufen", work, "von", tn, "Last gedeckt %", math.floor(mw))
    if tmin < 500 or work < tn or mw < 95 then r.ok = false end
  elseif t.sim == "smelter" then
    local done, idle = 0, 0
    for _,f in pairs(s.find_entities_filtered{type="furnace"}) do
      done = done + f.products_finished
      if f.products_finished == 0 then idle = idle + 1 end
    end
    local onbelt = 0
    for _,b in pairs(s.find_entities_filtered{type="transport-belt"}) do onbelt = onbelt + b.get_item_count(t.product) end
    out(t.name, "Schmelze: Platten", done, "untätige Öfen", idle, "auf Band", onbelt)
    if t.verbose then
      local st = {}
      for _,e in pairs(s.find_entities_filtered{type={"furnace","inserter"}}) do
        local k = e.status; for n,v in pairs(defines.entity_status) do if v == k then k = n end end
        st[e.name .. "/" .. tostring(k)] = (st[e.name .. "/" .. tostring(k)] or 0) + 1
      end
      local items = {}
      for _,b in pairs(s.find_entities_filtered{type={"transport-belt","underground-belt","splitter"}}) do
        for i=1,2 do for _,c in pairs(b.get_transport_line(i).get_contents()) do items[c.name] = (items[c.name] or 0) + c.count end end
      end
      out(t.name, "  Status", serpent.line(st), "Bänder", serpent.line(items))
    end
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
    local ps = game.forces.player.get_item_production_statistics(realsurf(s))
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
    for _,it in pairs(t.expect_made or {}) do
      if not ps.input_counts[it] then out(t.name, "FEHLER nicht hergestellt:", it) r.ok = false end
    end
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
      if (a < 1 or b < 1) and not t.slow_start then r.ok = false end   -- slow_start: großes Schiff, Kaltstart dauert länger als der Test
    end
    local armed, empty = 0, {}
    for _,tu in pairs(s.find_entities_filtered{type="ammo-turret"}) do
      if tu.get_item_count() == 0 then empty[#empty+1] = serpent.line(tu.position) else armed = armed + 1 end
    end
    if t.fusion then
      local work, tn = 0, 0
      for _,g in pairs(s.find_entities_filtered{type={"fusion-generator","fusion-reactor"}}) do
        tn = tn + 1
        local st = g.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
        out(t.name, "  Fusion", g.name, st)
        if g.status == defines.entity_status.working or g.status == defines.entity_status.normal or g.status == defines.entity_status.full_output then work = work + 1 end
      end
      out(t.name, "Fusion: laufen", work, "von", tn)
      if work < tn then r.ok = false end
    end
    if t.turrets_min then
      out(t.name, "Türme mit Munition", armed, "von", armed + #empty)
      if armed < t.turrets_min then r.ok = false end
    else
      for _,p in pairs(empty) do out(t.name, "FEHLER Turm ohne Munition", p) r.ok=false end
    end
  end
  if r.drives then
    local states, waiting = {}, 0
    if t.verbose then
      for _,pm in pairs(s.find_entities_filtered{name="pump"}) do
        local st = pm.status; for k,v in pairs(defines.entity_status) do if v == st then st = k end end
        out(t.name, "  Pumpe", string.format("%.1f,%.1f", pm.position.x - r.off.x, pm.position.y - r.off.y), st)
      end
      for _,sg in pairs(s.find_entities_filtered{type={"rail-signal","rail-chain-signal"}}) do
        local st = sg.signal_state; for k,v in pairs(defines.signal_state) do if v == st then st = k end end
        out(t.name, "  Signal", sg.name, string.format("%.1f,%.1f", sg.position.x - r.off.x, sg.position.y - r.off.y), sg.direction, st)
      end
    end
    for _,dr in pairs(r.drives) do
      local tr = dr.train
      local sn = tostring(tr.state)
      for k,v in pairs(defines.train_state) do if v == tr.state then sn = k end end
      local p = tr.front_stock.position
      local ok
      if t.expect_state then
        ok = sn == t.expect_state
        local b = t.inside
        if b then ok = ok and p.x - r.off.x >= b[1] and p.x - r.off.x <= b[3] and p.y - r.off.y >= b[2] and p.y - r.off.y <= b[4] end
        ok = ok or tr.state == defines.train_state.wait_station
      else
        ok = tr.state == defines.train_state.wait_station
        if ok and dr.goal then ok = math.abs(p.x - dr.goal.position.x) + math.abs(p.y - dr.goal.position.y) < 16 end
      end
      if t.verbose then
        local sg = tr.signal
        out(t.name, "  Zug wartet an", sg and sg.valid and string.format("%s %.1f,%.1f", sg.name, sg.position.x - r.off.x, sg.position.y - r.off.y) or "-",
            "Pfad", tr.has_path and tr.path and tr.path.size or "-", "Ende", tr.path_end_rail and string.format("%.0f,%.0f", tr.path_end_rail.position.x - r.off.x, tr.path_end_rail.position.y - r.off.y) or "-")
      end
      out(t.name, "Fahrt", dr.idx, sn, string.format("%.0f,%.0f", p.x - r.off.x, p.y - r.off.y), tr.station and tr.station.backer_name or "", ok and "ok" or "NICHT AM ZIEL")
      if not ok then r.ok = false end
      if dr.d.check == "fluid_loaded" then
        local a = 0; for _,w in pairs(tr.fluid_wagons) do a = a + w.get_fluid_count() end
        out(t.name, "Flüssigkeit im Zug:", math.floor(a)); if a < 1000 then r.ok = false end
      elseif dr.d.check == "fluid_unloaded" then
        local a = 0; for _,tk in pairs(s.find_entities_filtered{type="storage-tank"}) do a = a + tk.get_fluid_count() end
        out(t.name, "Flüssigkeit in Tanks:", math.floor(a)); if a < 1000 then r.ok = false end
      elseif dr.d.check == "loaded" then
        local c = 0; for _,w in pairs(tr.cargo_wagons) do c = c + w.get_item_count() end
        out(t.name, "Zug geladen:", c); if c == 0 then r.ok = false end
      elseif dr.d.check == "unloaded" then
        local c = 0; for _,ch in pairs(s.find_entities_filtered{type="container"}) do c = c + ch.get_item_count() end
        out(t.name, "Entladen in Kisten:", c); if c == 0 then r.ok = false end
      end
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
