// Interactive 3D Modular CAD Timeline Viewer for the Replicator (Rev S -> Asymptotic Ultimate).
// Data: assets/cad/desktop.{json,bin}, upgrades.{json,bin}, ultimate_barrel.{json,bin}, timeline.json, modules.json.
// Built by tools/build_cad_model.py from the native Swift twin + OpenCascade/CadQuery B-rep suite.
const root = document.getElementById('cad-viewer');
if (root) start(root).catch((err) => fail(root, err));

function fail(el, err) {
  console.error(err);
  el.classList.add('cad-failed');
  const note = el.querySelector('.cad-note');
  if (note) note.textContent = 'The 3D viewer could not start in this browser. The studio renders on this page show the same CAD models.';
}

async function start(el) {
  const THREE = await import('three');
  const { OrbitControls } = await import('three/addons/controls/OrbitControls.js');
  const base = el.dataset.model;
  const dir = base.slice(0, base.lastIndexOf('/') + 1);

  const [deskMeta, deskBuf, modsInfo, timeline] = await Promise.all([
    fetch(base + '.json').then((r) => r.json()),
    fetch(base + '.bin').then((r) => r.arrayBuffer()),
    fetch(el.dataset.modules || dir + 'modules.json').then((r) => (r.ok ? r.json() : null)).catch(() => null),
    fetch(el.dataset.timeline || dir + 'timeline.json').then((r) => (r.ok ? r.json() : null)).catch(() => null),
  ]);

  const MOD_IDS = ['M01', 'M02', 'M03', 'M04', 'M05', 'M06', 'M07', 'M08'];
  const MOD_COLOR = {
    M01: '#186b60', M02: '#9a542e', M03: '#2f5aa0', M04: '#7a4f9a',
    M05: '#8f6d10', M06: '#3f7a28', M07: '#55616b', M08: '#a83f3f',
  };
  const BADGE = {
    derived: ['Derived', 'bd-derived'],
    simulated: ['Simulated', 'bd-sim'],
    documented: ['Documented', 'bd-doc'],
    decision: ['Design decision', 'bd-dec'],
    open: ['Open', 'bd-open'],
    claim: ['Claim', 'bd-claim'],
    assumed: ['Assumed', 'bd-open'],
  };
  const modById = Object.fromEntries(((modsInfo && modsInfo.modules) || []).map((m) => [m.id, m]));
  const procById = Object.fromEntries(((timeline && timeline.manufacturing_processes) || []).map((p) => [p.id, p]));
  const stages = (timeline && timeline.stages) || [];
  const replaceRules = (timeline && timeline.replace_rules) || {};

  // DOM helpers
  function el2(tag, text, attrs) {
    const n = document.createElement(tag);
    if (text != null) n.textContent = text;
    for (const k in attrs || {}) n.setAttribute(k, attrs[k]);
    return n;
  }
  function link(href, label) { return el2('a', label + ' →', { href, class: 'cad-link' }); }
  function mkBadge(key) {
    const b = BADGE[String(key || '').toLowerCase()] || [key, 'bd-open'];
    return el2('span', b[0], { class: 'bd ' + b[1] });
  }

  // Three.js scene setup
  const stageEl = el.querySelector('.cad-stage');
  const tip = el.querySelector('.cad-tip');
  const panel = el.querySelector('.cad-panel');
  const legend = el.querySelector('.cad-legend');
  const bar = el.querySelector('.cad-bar');

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0xf4f6f1);
  const renderer = new THREE.WebGLRenderer({ antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.localClippingEnabled = true;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.04;
  stageEl.appendChild(renderer.domElement);

  const camera = new THREE.PerspectiveCamera(32, 1, 15, 14000);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;

  scene.add(new THREE.HemisphereLight(0xffffff, 0x9aa59a, 1.2));
  const sun = new THREE.DirectionalLight(0xfffdf8, 1.55);
  sun.position.set(1100, 1800, 950);
  scene.add(sun);
  const fill = new THREE.DirectionalLight(0xdceaff, 0.72);
  fill.position.set(-1100, 700, -900);
  scene.add(fill);
  const rim = new THREE.DirectionalLight(0xeefcf8, 0.45);
  rim.position.set(-700, 1200, 1100);
  scene.add(rim);

  // Architectural 45° front-right corner cutaway plane in Three.js frame:
  // CAD (x, y, z) -> Three.js (x, z, -y). Front (+x_cad) is +X, right (-y_cad) is +Z.
  // Normal (-0.707, 0, -0.707) clips points where (x + z)*0.707 > constant!
  const clip = new THREE.Plane(new THREE.Vector3(-Math.SQRT1_2, 0, -Math.SQRT1_2), 9999);

  const deskGroup = new THREE.Group();
  const upgGroup = new THREE.Group();
  const barrelGroup = new THREE.Group();
  barrelGroup.visible = false;
  scene.add(deskGroup, upgGroup, barrelGroup);

  const asmById = Object.fromEntries((deskMeta.assemblies || []).map((a) => [a.id, a]));

  // Decode a packed binary CAD bundle into Three.js meshes
  function buildBundle(meta, buf, targetGroup, kind) {
    const nv = meta.counts.vertices;
    const src = new Float32Array(buf, 0, nv * 3);
    const pos = new Float32Array(nv * 3);
    for (let i = 0; i < nv; i++) {
      pos[3 * i] = src[3 * i];
      pos[3 * i + 1] = src[3 * i + 2];
      pos[3 * i + 2] = -src[3 * i + 1];
    }
    const idx = new Uint32Array(buf, nv * 12, meta.counts.indices);
    const posAttr = new THREE.BufferAttribute(pos, 3);
    const meshes = [];
    for (const p of meta.parts) {
      const geo = new THREE.BufferGeometry();
      geo.setAttribute('position', posAttr);
      geo.setIndex(new THREE.BufferAttribute(idx.subarray(p.tri[0] * 3, (p.tri[0] + p.tri[1]) * 3), 1));
      const [a, b, c, d, e, f] = p.bbox;
      geo.boundingBox = new THREE.Box3(new THREE.Vector3(a, c, -e), new THREE.Vector3(d, f, -b));
      geo.boundingSphere = new THREE.Sphere();
      geo.boundingBox.getBoundingSphere(geo.boundingSphere);
      const m = (meta.materials && meta.materials[p.matKey]) || { color: [0.55, 0.55, 0.55], opacity: 1 };
      const col = new THREE.Color(m.color[0], m.color[1], m.color[2]);
      const op = m.opacity != null ? m.opacity : 1;
      const emis = m.emissive || 0;
      const mat = new THREE.MeshStandardMaterial({
        color: col.clone(),
        roughness: m.roughness != null ? m.roughness : (op < 1 ? 0.14 : 0.56),
        metalness: m.metalness != null ? m.metalness : (op < 1 ? 0.05 : 0.22),
        flatShading: true,
        side: THREE.DoubleSide,
        transparent: op < 0.99,
        opacity: op,
        depthWrite: op >= 0.99,
        clippingPlanes: [clip],
        emissive: emis > 0 ? col.clone() : new THREE.Color(0x000000),
        emissiveIntensity: emis > 0 ? emis * 0.9 : 0,
      });
      const mesh = new THREE.Mesh(geo, mat);
      const ex = p.explode || [0, 0, 0];
      // Convert CAD explode (x, y, z) to Three.js (x, z, -y)
      const exVec = new THREE.Vector3(ex[0], ex[2], -ex[1]);
      mesh.userData = {
        part: p,
        kind,
        baseColor: col.clone(),
        baseOpacity: op,
        baseEmissive: emis > 0 ? col.clone() : new THREE.Color(0x000000),
        baseEmissiveInt: emis > 0 ? emis * 0.9 : 0,
        glass: op < 0.55 && !p.keepout && p.matKey !== 'opticalBeam',
        beam: p.matKey === 'opticalBeam',
        keepout: Boolean(p.keepout),
        explodeDir: exVec,
        animSlide: 0,
        pulse: 0,
      };
      targetGroup.add(mesh);
      meshes.push(mesh);
    }
    return meshes;
  }

  const deskEntries = buildBundle(deskMeta, deskBuf, deskGroup, 'desktop');
  let upgEntries = [];
  let barrelEntries = [];
  let upgPromise = null;
  let barrelPromise = null;

  function ensureUpgrades() {
    if (upgPromise) return upgPromise;
    upgPromise = Promise.all([
      fetch(dir + 'upgrades.json').then((r) => (r.ok ? r.json() : null)),
      fetch(dir + 'upgrades.bin').then((r) => (r.ok ? r.arrayBuffer() : null)),
    ]).then(([meta, buf]) => {
      if (meta && buf) {
        upgEntries = buildBundle(meta, buf, upgGroup, 'upgrade');
        applyState(false);
      }
      return upgEntries;
    }).catch((err) => { console.warn('upgrades load skipped', err); return []; });
    return upgPromise;
  }

  function ensureBarrel() {
    if (barrelPromise) return barrelPromise;
    barrelPromise = Promise.all([
      fetch(dir + 'ultimate_barrel.json').then((r) => (r.ok ? r.json() : null)),
      fetch(dir + 'ultimate_barrel.bin').then((r) => (r.ok ? r.arrayBuffer() : null)),
    ]).then(([meta, buf]) => {
      if (meta && buf) {
        barrelEntries = buildBundle(meta, buf, barrelGroup, 'barrel');
        applyState(false);
      }
      return barrelEntries;
    }).catch((err) => { console.warn('barrel load skipped', err); return []; });
    return barrelPromise;
  }

  // Kick off background preloading quietly so timeline scrubbing feels instant
  setTimeout(() => { ensureUpgrades().then(() => setTimeout(ensureBarrel, 400)); }, 250);

  // ---------------- State ----------------
  let dirty = true;
  let stageIdx = 0;
  let customMode = false;
  let modStates = stages[0] ? { ...stages[0].module_states } : Object.fromEntries(MOD_IDS.map((m) => [m, 'R1']));
  let activeModel = 'desktop'; // 'desktop' | 'ultimate_barrel'
  let explodeT = 0, explodeTarget = 0;
  let liftMm = 0, liftTarget = 0;
  let cutVal = 100;
  let colorMode = 'material'; // 'material' | 'module' | 'process'
  let showGlass = true;
  let showKeepouts = false;
  let hover = null, selected = null, isolatedAsm = null, isoModule = null;
  const hiddenAsm = new Set();
  let playing = false, playTimer = null;

  // Smooth camera glide target (cancelled immediately on manual pointer drag)
  let camGoalPos = null, camGoalTgt = null;
  controls.addEventListener('start', () => {
    camGoalPos = null; camGoalTgt = null;
    if (playing) setPlaying(false);
  });

  function cameraPresetCoords(presetKey) {
    const isB = activeModel === 'ultimate_barrel';
    const aspect = Math.max(0.45, (stageEl.clientWidth || 720) / Math.max(260, stageEl.clientHeight || 560));
    const narrowPad = aspect < 0.95 ? (0.98 / aspect) : 1.0;
    const stdKeys = new Set(['iso', 'front', 'rear', 'top', 'side']);
    if (isB && stdKeys.has(presetKey)) {
      const c = new THREE.Vector3(0, 1140, 0);
      const s = 3.55 * narrowPad;
      const mapB = {
        iso: [1180 * s, 520 * s, 960 * s],
        front: [1750 * s, 260 * s, 0],
        rear: [-1750 * s, 260 * s, 0],
        top: [1, 2100 * s, 1],
        side: [0, 260 * s, 1750 * s],
      };
      const v = mapB[presetKey] || mapB.iso;
      return { pos: new THREE.Vector3(c.x + v[0], c.y + v[1], c.z + v[2]), tgt: c };
    }
    const p = (timeline && timeline.camera_presets && timeline.camera_presets[presetKey]) || null;
    if (p) {
      // camera_presets offset/target are already in Three.js (x, y_up, z); pad on narrow portrait viewports so edges never clip
      const pad = (presetKey === 'barrel_iso' || presetKey === 'iso') ? narrowPad : 1.0;
      return {
        pos: new THREE.Vector3(p.target[0] + p.offset[0] * pad, p.target[1] + p.offset[1] * pad, p.target[2] + p.offset[2] * pad),
        tgt: new THREE.Vector3(p.target[0], p.target[1], p.target[2]),
      };
    }
    const c = isB ? new THREE.Vector3(0, 1140, 0) : new THREE.Vector3(0, 320, 0);
    const s = (isB ? 3.55 : 1.0) * narrowPad;
    const map = {
      iso: [1180 * s, 520 * s, 960 * s],
      front: [1750 * s, 260 * s, 0],
      rear: [-1750 * s, 260 * s, 0],
      top: [1, 2100 * s, 1],
      side: [0, 260 * s, 1750 * s],
    };
    const v = map[presetKey] || map.iso;
    return { pos: new THREE.Vector3(c.x + v[0], c.y + v[1], c.z + v[2]), tgt: c };
  }

  function glideTo(presetKey, instant = false) {
    const { pos, tgt } = cameraPresetCoords(presetKey);
    if (instant) {
      camera.position.copy(pos);
      controls.target.copy(tgt);
      controls.update();
      camGoalPos = null; camGoalTgt = null;
    } else {
      camGoalPos = pos;
      camGoalTgt = tgt;
    }
    dirty = true;
  }

  // ---------------- Build Enhanced Controls UI ----------------
  // 1) Timeline strip above .cad-bar
  const tlWrap = el2('div', null, { class: 'cad-timeline' });
  const tlTop = el2('div', null, { class: 'cad-tl-head' });
  const playBtn = el2('button', '▶ Play upgrade timeline', { type: 'button', class: 'cad-play', 'aria-pressed': 'false' });
  const prevBtn = el2('button', '← Prev', { type: 'button', class: 'cad-btn' });
  const nextBtn = el2('button', 'Next →', { type: 'button', class: 'cad-btn' });
  const focusBtn = el2('button', 'Focus upgraded bay', { type: 'button', class: 'cad-btn' });
  const tlScrub = el2('input', null, { type: 'range', min: '0', max: String(Math.max(0, stages.length - 1)), value: '0', 'aria-label': 'Upgrade timeline stage' });
  tlTop.append(playBtn, prevBtn, nextBtn, tlScrub, focusBtn);

  const tlSteps = el2('div', null, { class: 'cad-tl-steps', role: 'tablist', 'aria-label': 'Evolution stages T0 to T9' });
  const stepBtns = [];
  stages.forEach((s, i) => {
    const b = el2('button', s.short, { type: 'button', class: 'cad-step', 'data-idx': String(i), 'aria-selected': String(i === 0) });
    b.addEventListener('click', () => { setPlaying(false); setStage(i, true); });
    stepBtns.push(b);
    tlSteps.append(b);
  });

  const tlBanner = el2('div', null, { class: 'cad-tl-banner' });
  tlWrap.append(tlTop, tlSteps, tlBanner);
  bar.before(tlWrap);

  // 2) Enhance .cad-bar with Lift slider, Color Mode selector, Keep-outs toggle, & Bay Focus views
  const explodeInput = el.querySelector('#cad-explode');
  const cutInput = el.querySelector('#cad-cut');
  const glassBox = el.querySelector('#cad-glass');

  const liftLabel = el2('label', 'Lift head ');
  const liftInput = el2('input', null, { id: 'cad-lift', type: 'range', min: '0', max: '265', value: '0' });
  liftLabel.append(liftInput);
  explodeInput.parentElement.before(liftLabel);

  const koLabel = el2('label', null, { class: 'cad-check' });
  const koBox = el2('input', null, { id: 'cad-keepouts', type: 'checkbox' });
  koLabel.append(koBox, document.createTextNode(' Keep-out bays'));
  glassBox.parentElement.after(koLabel);

  const colorWrap = el2('span', null, { class: 'cad-colormode', role: 'group', 'aria-label': 'Coloring mode' });
  const colorBtns = [];
  for (const [key, lbl] of [['material', 'Materials'], ['module', 'Modules'], ['process', 'Manufacturing']]) {
    const cb = el2('button', lbl, { type: 'button', class: 'cad-seg', 'data-cm': key, 'aria-pressed': String(key === 'material') });
    cb.addEventListener('click', () => {
      colorMode = key;
      colorBtns.forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.cm === key)));
      applyVisuals();
      renderColorLegend();
    });
    colorBtns.push(cb);
    colorWrap.append(cb);
  }
  koLabel.after(colorWrap);

  // 3) Module pills row (M01-M08 with live active rung tags!)
  const modBar = el2('div', null, { class: 'cad-mods', role: 'group', 'aria-label': 'Isolate a module' });
  modBar.append(el2('span', 'Module', { class: 'eyebrow' }));
  const pills = [];
  const mkPill = (id, label) => {
    const b = el2('button', null, { type: 'button', class: 'cad-pill', 'data-mod': id, 'aria-pressed': String(id === 'all') });
    b.append(el2('span', label, { class: 'cad-pill-id' }));
    if (id !== 'all') {
      b.style.setProperty('--mc', MOD_COLOR[id] || '#55616b');
      b.append(el2('small', 'R1', { class: 'cad-pill-rung' }));
    }
    b.addEventListener('click', () => pickModule(id === 'all' ? null : (isoModule === id ? null : id)));
    pills.push(b);
    modBar.append(b);
  };
  mkPill('all', 'All');
  for (const id of MOD_IDS) mkPill(id, id);

  // Bay focus quick buttons on the right of modBar
  const bayWrap = el2('span', null, { class: 'cad-bayfocus' });
  for (const [k, lbl] of [['plinth_core', 'Plinth Core'], ['fiber_spine', 'Spine'], ['chamber_panels', 'Chamber'], ['bucket_feed', 'Bucket']]) {
    const fb = el2('button', lbl, { type: 'button', class: 'cad-btn' });
    fb.addEventListener('click', () => {
      if (k === 'plinth_core' && cutVal > 55) { cutVal = 42; cutInput.value = '42'; updateClip(); }
      if (k === 'fiber_spine' && cutVal > 68) { cutVal = 58; cutInput.value = '58'; updateClip(); }
      glideTo(k);
    });
    bayWrap.append(fb);
  }
  modBar.append(bayWrap);
  bar.after(modBar);

  // 4) Dynamic manufacturing/module legend strip (shown when colorMode !== 'material')
  const colorLegend = el2('div', null, { class: 'cad-clegend', hidden: '' });
  modBar.after(colorLegend);

  // Assembly list in sidebar
  for (const a of deskMeta.assemblies) {
    if (a.id === 'keepout') continue;
    const li = el2('li');
    const vis = el2('input', null, { type: 'checkbox', checked: '', 'aria-label': 'Show ' + a.title });
    vis.addEventListener('change', () => { vis.checked ? hiddenAsm.delete(a.id) : hiddenAsm.add(a.id); applyVisuals(); });
    const b = el2('button', a.title, { type: 'button', 'data-asm': a.id, 'aria-pressed': 'false' });
    b.addEventListener('click', () => {
      isolatedAsm = isolatedAsm === a.id ? null : a.id;
      legend.querySelectorAll('button[data-asm]').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.asm === isolatedAsm)));
      applyVisuals();
      renderAssemblyPanel(a);
    });
    li.append(vis, b);
    legend.append(li);
  }

  // ---------------- Stage & Visibility Logic ----------------
  function currentEntries() {
    if (activeModel === 'ultimate_barrel') return barrelEntries;
    return deskEntries.concat(upgEntries);
  }

  function partActiveInState(mesh) {
    const u = mesh.userData;
    const p = u.part;
    if (u.kind === 'barrel') return activeModel === 'ultimate_barrel';
    if (activeModel !== 'desktop') return false;
    if (u.keepout) return showKeepouts && !customMode && stageIdx === 0;

    const mod = p.module;
    const curRung = modStates[mod] || 'R1';
    if (u.kind === 'desktop') {
      if (hiddenAsm.has(p.assembly)) return false;
      const rules = (replaceRules[mod] && replaceRules[mod][curRung]) || [];
      for (const pref of rules) {
        if (p.id.includes(pref)) return false;
      }
      return true;
    }
    if (u.kind === 'upgrade') {
      if (p.rung === curRung) return true;
      if (p.rung === 'R2_feet' && curRung === 'R2') return true;
      return false;
    }
    return false;
  }

  function updateClip() {
    const maxSpan = activeModel === 'ultimate_barrel' ? 1050 : 320;
    const minSpan = activeModel === 'ultimate_barrel' ? -900 : -260;
    clip.constant = cutVal >= 100 ? 9999 : minSpan + (cutVal / 100) * (maxSpan - minSpan);
    dirty = true;
  }

  const asmWrap = el.querySelector('.cad-assemblies');
  function applyVisuals() {
    deskGroup.visible = activeModel === 'desktop';
    upgGroup.visible = activeModel === 'desktop';
    barrelGroup.visible = activeModel === 'ultimate_barrel';
    if (asmWrap) asmWrap.hidden = activeModel === 'ultimate_barrel';

    for (const m of currentEntries()) {
      const u = m.userData;
      const p = u.part;
      const active = partActiveInState(m);
      const visible = active && !(u.glass && !showGlass);
      m.visible = visible;
      if (!visible) continue;

      const ghost = (isolatedAsm && u.kind === 'desktop' && p.assembly !== isolatedAsm)
        || (isoModule && p.module !== isoModule);

      // Base color per mode
      let targetCol = u.baseColor;
      let targetEmis = u.baseEmissive;
      let targetEmisInt = u.baseEmissiveInt;
      if (colorMode === 'module') {
        targetCol = new THREE.Color(MOD_COLOR[p.module] || '#68736b');
        targetEmis = u.beam ? targetCol : new THREE.Color(0x000000);
        targetEmisInt = u.beam ? 0.6 : 0;
      } else if (colorMode === 'process') {
        const proc = procById[p.process];
        targetCol = new THREE.Color((proc && proc.color) || '#68736b');
        targetEmis = u.beam ? targetCol : new THREE.Color(0x000000);
        targetEmisInt = u.beam ? 0.6 : 0;
      }
      m.material.color.copy(targetCol);

      if (m === selected) {
        m.material.emissive.setHex(0x2a8f7f);
        m.material.emissiveIntensity = 0.72;
      } else if (m === hover) {
        m.material.emissive.setHex(0x1b5f55);
        m.material.emissiveIntensity = 0.48;
      } else if (u.pulse > 0.01) {
        m.material.emissive.setHex(0x14b8a6);
        m.material.emissiveIntensity = Math.max(targetEmisInt, u.pulse * 0.75);
      } else {
        m.material.emissive.copy(targetEmis);
        m.material.emissiveIntensity = targetEmisInt;
      }

      const op = ghost ? 0.07 : (u.keepout ? 0.24 : u.baseOpacity);
      m.material.opacity = op;
      m.material.transparent = ghost || op < 0.99;
      m.material.depthWrite = !(ghost || op < 0.99);
    }
    dirty = true;
  }

  function applyPositions() {
    const expScale = activeModel === 'ultimate_barrel' ? 380 : 185;
    for (const m of currentEntries()) {
      const u = m.userData;
      const p = u.part;
      const slideDist = u.animSlide * (activeModel === 'ultimate_barrel' ? 280 : 145);
      const liftY = p.moving ? liftMm * (activeModel === 'ultimate_barrel' ? 1.5 : 1.0) : 0;
      const d = u.explodeDir;
      m.position.set(
        d.x * (expScale * explodeT + slideDist),
        d.y * (expScale * explodeT + slideDist) + liftY,
        d.z * (expScale * explodeT + slideDist),
      );
    }
    dirty = true;
  }

  function updatePills() {
    for (const b of pills) {
      const id = b.dataset.mod;
      b.setAttribute('aria-pressed', String(id === (isoModule || 'all')));
      if (id !== 'all') {
        const st = modStates[id] || 'R1';
        const tag = b.querySelector('.cad-pill-rung');
        if (tag) tag.textContent = st === 'R2_feet' ? 'R2' : (st === 'R3-Barrel' ? 'R3' : st);
        const stObj = stages[stageIdx];
        b.classList.toggle('is-upgraded', !customMode && stObj && stObj.upgraded_modules.includes(id));
      }
    }
  }

  function renderStageBanner() {
    tlBanner.replaceChildren();
    if (customMode) {
      tlBanner.append(
        el2('strong', 'Custom module configuration · '),
        el2('span', MOD_IDS.map((id) => `${id} ${modStates[id]}`).join(' · ')),
      );
      return;
    }
    const st = stages[stageIdx];
    if (!st) return;
    const head = el2('div', null, { class: 'cad-tl-title' });
    head.append(el2('strong', `${st.id} · ${st.title} `));
    for (const b of st.badges || []) head.append(mkBadge(b));
    const sub = el2('p', st.what_arrives, { class: 'cad-tl-desc' });
    const metaRow = el2('div', null, { class: 'cad-tl-meta' });
    const compSt = timeline && timeline.complexity && timeline.complexity.stages;
    const cNow = compSt && compSt[st.id];
    const cBase = compSt && compSt.T0;
    let compTxt = '';
    if (cNow && cBase) {
      const pPct = cNow.parts < cBase.parts ? ` (−${Math.round((1 - cNow.parts / cBase.parts) * 100)}%)` : '';
      const mPct = cNow.moving === 0 ? ' (lift-free!)' : '';
      compTxt = `Complexity: ${cNow.parts} parts${pPct} · ${cNow.moving} moving${mPct} · ${cNow.wired} wired/elec`;
    }
    metaRow.append(
      el2('span', `Made by: ${st.made_by}`),
      el2('span', `Unlock gate: ${st.unlock_gate}`),
    );
    if (compTxt) metaRow.append(el2('span', compTxt, { class: 'cad-tl-comp' }));
    tlBanner.append(head, sub, metaRow);
  }

  function renderColorLegend() {
    colorLegend.replaceChildren();
    if (colorMode === 'material') {
      colorLegend.hidden = true;
      return;
    }
    colorLegend.hidden = false;
    const visible = currentEntries().filter((m) => m.visible);
    if (colorMode === 'module') {
      colorLegend.append(el2('span', 'Modules:', { class: 'eyebrow' }));
      for (const id of MOD_IDS) {
        const cnt = visible.filter((m) => m.userData.part.module === id).length;
        const item = el2('span', null, { class: 'cad-cleg-item' });
        const sw = el2('i', null, { style: `background:${MOD_COLOR[id]}` });
        item.append(sw, document.createTextNode(`${id} (${cnt})`));
        colorLegend.append(item);
      }
    } else if (colorMode === 'process') {
      colorLegend.append(el2('span', 'Manufacturing routes:', { class: 'eyebrow' }));
      const counts = {};
      for (const m of visible) {
        const k = m.userData.part.process || 'cnc_al';
        counts[k] = (counts[k] || 0) + 1;
      }
      for (const proc of (timeline && timeline.manufacturing_processes) || []) {
        if (!counts[proc.id]) continue;
        const item = el2('span', null, { class: 'cad-cleg-item', title: proc.description });
        item.append(el2('i', null, { style: `background:${proc.color}` }), document.createTextNode(`${proc.short} (${counts[proc.id]})`));
        colorLegend.append(item);
      }
    }
  }

  function renderOverviewPanel() {
    panel.replaceChildren();
    const st = stages[stageIdx];
    panel.append(
      el2('span', customMode ? 'Custom mix' : `${st.id} · active machine state`, { class: 'eyebrow' }),
      el2('h3', customMode ? 'Subsystem configurator' : st.title),
      el2('p', 'Click any 3D part to inspect its manufacturing route and bounds, or click an M01–M08 pill to isolate and swap a single subsystem.', { class: 'cad-hint' }),
    );
    const list = el2('div', null, { class: 'cad-matrix' });
    for (const id of MOD_IDS) {
      const row = el2('button', null, { type: 'button', class: 'cad-mrow' });
      const chip = el2('span', id, { class: 'cad-mchip', style: `background:${MOD_COLOR[id]}` });
      const info = modById[id];
      const r = modStates[id] || 'R1';
      row.append(chip, el2('span', info ? info.name : id, { class: 'cad-mname' }), el2('span', r === 'R2_feet' ? 'R2' : (r === 'R3-Barrel' ? 'R3' : r), { class: 'cad-mrung' }));
      if (!customMode && st && st.upgraded_modules.includes(id)) row.classList.add('is-hot');
      row.addEventListener('click', () => pickModule(id));
      list.append(row);
    }
    panel.append(list);
  }

  function renderAssemblyPanel(a) {
    panel.replaceChildren(
      el2('span', 'Rung 1 assembly', { class: 'eyebrow' }),
      el2('h3', a.title),
      el2('p', a.summary),
      el2('p', `${deskMeta.parts.filter((p) => p.assembly === a.id).length} parts in Rev S`, { class: 'cad-meta' }),
      el2('div', null, { class: 'cad-links' }),
    );
    panel.querySelector('.cad-links').append(link(a.subsystem, a.subsystemLabel), link(a.guide, a.guideLabel));
  }

  function sizeStr(p) {
    return [p.bbox[3] - p.bbox[0], p.bbox[4] - p.bbox[1], p.bbox[5] - p.bbox[2]]
      .map((v) => Math.round(v * 10) / 10).join(' × ');
  }

  function selectMesh(m) {
    selected = m;
    applyVisuals();
    if (!m) {
      if (isoModule) pickModule(isoModule);
      else renderOverviewPanel();
      return;
    }
    const p = m.userData.part;
    const proc = procById[p.process];
    panel.replaceChildren();
    panel.append(
      el2('span', `${p.module} · ${p.rung || 'Rung 1'}`, { class: 'eyebrow' }),
      el2('h3', p.name),
    );
    const bwrap = el2('div', null, { class: 'cad-part-badges' });
    bwrap.append(mkBadge(p.register || 'derived'));
    if (proc) {
      const pp = el2('span', proc.short, { class: 'cad-proc-pill', style: `--pc:${proc.color}` });
      bwrap.append(pp);
    }
    panel.append(bwrap);
    const asm = asmById[p.assembly];
    panel.append(
      el2('p', p.text || (asm && asm.summary) || ''),
      el2('p', `${p.material} · ${sizeStr(p)} mm` + (p.massKg ? ` · ${p.massKg} kg` : ''), { class: 'cad-meta' }),
    );
    const links = el2('div', null, { class: 'cad-links' });
    if (p.subsystem) links.append(link(p.subsystem, p.subsystemLabel));
    if (p.guide) links.append(link(p.guide, p.guideLabel));
    panel.append(links);
    const isoBtn = el2('button', isoModule === p.module ? 'Show all modules' : `Isolate ${p.module}`, { type: 'button', class: 'cad-btn' });
    isoBtn.addEventListener('click', () => pickModule(isoModule === p.module ? null : p.module));
    panel.append(isoBtn);
  }

  function pickModule(id) {
    isoModule = id;
    updatePills();
    applyVisuals();
    renderColorLegend();
    if (!id) { renderOverviewPanel(); return; }
    const info = modById[id] || { name: id, kid: '', rungs: [], links: [] };
    const visCount = currentEntries().filter((m) => m.visible && m.userData.part.module === id).length;
    panel.replaceChildren(
      el2('span', `${id} · active ${modStates[id] || 'R1'}`, { class: 'eyebrow' }),
      el2('h3', info.name),
      el2('p', info.kid),
      el2('p', `${visCount} active parts visible in 3D. Everything else is faded.`, { class: 'cad-meta' }),
    );

    // Individual module rung override switcher (available on desktop model)
    if (activeModel === 'desktop') {
      const sw = el2('div', null, { class: 'cad-rung-switch' });
      sw.append(el2('span', 'Preview rung:', { class: 'cad-meta' }));
      const opts = ['M01', 'M03', 'M05'].includes(id) ? ['R1', 'R1.5', 'R2', 'R3'] : ['R1', 'R2', 'R3'];
      for (const r of opts) {
        const rb = el2('button', r, { type: 'button', class: 'cad-seg', 'aria-pressed': String(modStates[id] === r) });
        rb.addEventListener('click', async () => {
          if (r !== 'R1') await ensureUpgrades();
          customMode = true;
          modStates[id] = r;
          triggerArrivalAnimation([id]);
          applyState(false);
          pickModule(id);
        });
        sw.append(rb);
      }
      panel.append(sw);
    }

    const wrap = el2('div', null, { class: 'cad-rungs' });
    (info.rungs || []).forEach((r, i) => {
      const box = el2('div', null, { class: `mod-rung r${i + 1}` });
      const cur = modStates[id] || 'R1';
      if ((i === 0 && (cur === 'R1' || cur === 'R1.5')) || (i === 1 && (cur === 'R2' || cur === 'R2_feet')) || (i === 2 && cur.startsWith('R3'))) {
        box.classList.add('is-active-rung');
      }
      box.append(el2('span', `Rung ${i + 1} · ${r.title}`, { class: 'mod-rn' }));
      for (const k of r.badges) box.append(mkBadge(k));
      box.append(el2('p', r.short || r.text));
      wrap.append(box);
    });
    panel.append(wrap);
    const links = el2('div', null, { class: 'cad-links' });
    links.append(link('upgrades.html#' + id.toLowerCase(), 'Swap card for ' + id));
    for (const [label, href] of info.links || []) links.append(link(href, label));
    panel.append(links);
  }

  function triggerArrivalAnimation(modules) {
    const modSet = new Set(modules || []);
    if (!modSet.size) return;
    for (const m of upgEntries) {
      if (modSet.has(m.userData.part.module) && partActiveInState(m)) {
        m.userData.animSlide = 1.0;
        m.userData.pulse = 1.0;
      }
    }
  }

  function applyState(moveCam = false) {
    const noLift = activeModel === 'ultimate_barrel' || modStates.M07 === 'R3';
    if (noLift) {
      liftTarget = 0;
      liftInput.value = '0';
      liftInput.disabled = true;
      liftLabel.style.opacity = '0.45';
      liftLabel.title = 'Open-alcove stage — top enclosure and lift mechanism retired';
    } else {
      liftInput.disabled = false;
      liftLabel.style.opacity = '1';
      liftLabel.title = 'Raise the moving Rev S head stage (0–265 mm)';
    }
    updatePills();
    renderStageBanner();
    updateClip();
    applyVisuals();
    applyPositions();
    renderColorLegend();
    if (!selected) {
      if (isoModule) pickModule(isoModule);
      else renderOverviewPanel();
    }
    if (moveCam && stages[stageIdx]) {
      glideTo(stages[stageIdx].camera);
    }
  }

  async function setStage(idx, moveCam = false) {
    const clamped = Math.max(0, Math.min(stages.length - 1, idx));
    const st = stages[clamped];
    if (!st) return;
    const prevModel = activeModel;
    stageIdx = clamped;
    customMode = false;
    modStates = { ...st.module_states };
    activeModel = st.model || 'desktop';
    tlScrub.value = String(stageIdx);
    stepBtns.forEach((b, i) => b.setAttribute('aria-selected', String(i === stageIdx)));

    if (activeModel === 'ultimate_barrel') {
      await ensureBarrel();
      if (prevModel !== 'ultimate_barrel') {
        cutVal = st.cut_suggestion || 100;
        cutInput.value = String(cutVal);
        glideTo('barrel_iso');
      }
    } else {
      if (stageIdx > 0) await ensureUpgrades();
      if (prevModel === 'ultimate_barrel') {
        glideTo(st.camera || 'iso');
      }
      if (st.cut_suggestion != null) {
        cutVal = st.cut_suggestion;
        cutInput.value = String(cutVal);
      }
      triggerArrivalAnimation(st.upgraded_modules);
    }
    selected = null;
    applyState(moveCam);
  }

  function setPlaying(on) {
    playing = on;
    playBtn.setAttribute('aria-pressed', String(on));
    playBtn.textContent = on ? '⏸ Pause timeline' : '▶ Play upgrade timeline';
    if (playTimer) { clearInterval(playTimer); playTimer = null; }
    if (on) {
      playTimer = setInterval(() => {
        const next = (stageIdx + 1) % stages.length;
        setStage(next, true);
      }, 3800);
    }
  }

  // ---------------- Event Wiring ----------------
  playBtn.addEventListener('click', () => setPlaying(!playing));
  prevBtn.addEventListener('click', () => { setPlaying(false); setStage(stageIdx - 1, true); });
  nextBtn.addEventListener('click', () => { setPlaying(false); setStage(stageIdx + 1, true); });
  focusBtn.addEventListener('click', () => {
    const st = stages[stageIdx];
    if (st) {
      if (st.cut_suggestion != null) { cutVal = st.cut_suggestion; cutInput.value = String(cutVal); updateClip(); }
      glideTo(st.camera);
    }
  });
  tlScrub.addEventListener('input', () => { setPlaying(false); setStage(Number(tlScrub.value), false); });

  explodeInput.addEventListener('input', () => { explodeTarget = Number(explodeInput.value) / 100; dirty = true; });
  liftInput.addEventListener('input', () => { liftTarget = Number(liftInput.value); dirty = true; });
  cutInput.addEventListener('input', () => { cutVal = Number(cutInput.value); updateClip(); });
  glassBox.addEventListener('change', () => { showGlass = glassBox.checked; applyVisuals(); renderColorLegend(); });
  koBox.addEventListener('change', () => { showKeepouts = koBox.checked; applyVisuals(); });
  el.querySelectorAll('[data-view]').forEach((b) => b.addEventListener('click', () => glideTo(b.dataset.view)));
  el.querySelector('#cad-reset').addEventListener('click', () => {
    setPlaying(false);
    explodeInput.value = '0'; explodeTarget = 0;
    liftInput.value = '0'; liftTarget = 0;
    cutInput.value = '100'; cutVal = 100;
    glassBox.checked = true; showGlass = true;
    koBox.checked = false; showKeepouts = false;
    colorMode = 'material';
    colorBtns.forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.cm === 'material')));
    hiddenAsm.clear(); isolatedAsm = null; isoModule = null; selected = null;
    legend.querySelectorAll('input').forEach((i) => { i.checked = true; });
    legend.querySelectorAll('button[data-asm]').forEach((b) => b.setAttribute('aria-pressed', 'false'));
    setStage(0, false);
    glideTo('iso');
  });

  // Pointer raycasting
  const ray = new THREE.Raycaster();
  const ndc = new THREE.Vector2();
  function pick(ev) {
    const r = renderer.domElement.getBoundingClientRect();
    ndc.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    const hits = ray.intersectObjects(currentEntries().filter((m) => m.visible), false)
      .filter((h) => clip.distanceToPoint(h.point) >= 0);
    return (hits.find((h) => !h.object.userData.glass && !h.object.userData.keepout) || hits[0] || {}).object || null;
  }

  renderer.domElement.addEventListener('pointermove', (ev) => {
    if (ev.buttons) { tip.hidden = true; return; }
    const m = pick(ev);
    if (m !== hover) { hover = m; applyVisuals(); }
    if (!m) { tip.hidden = true; renderer.domElement.style.cursor = 'grab'; return; }
    const p = m.userData.part;
    const proc = procById[p.process];
    tip.hidden = false;
    tip.replaceChildren(
      el2('strong', p.name),
      el2('span', `${p.module} · ${p.rung || 'Rung 1'}` + (proc ? ` · ${proc.short}` : '')),
      el2('small', `${p.material} · ${sizeStr(p)} mm`),
    );
    const r = stageEl.getBoundingClientRect();
    tip.style.left = Math.min(ev.clientX - r.left + 14, r.width - 240) + 'px';
    tip.style.top = Math.min(ev.clientY - r.top + 14, r.height - 86) + 'px';
    renderer.domElement.style.cursor = 'pointer';
  });
  renderer.domElement.addEventListener('pointerleave', () => { hover = null; tip.hidden = true; applyVisuals(); });
  let down = null;
  renderer.domElement.addEventListener('pointerdown', (ev) => { down = [ev.clientX, ev.clientY]; });
  renderer.domElement.addEventListener('pointerup', (ev) => {
    if (!down || Math.hypot(ev.clientX - down[0], ev.clientY - down[1]) > 5) return;
    selectMesh(pick(ev));
  });

  function resize() {
    const w = stageEl.clientWidth, h = stageEl.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    dirty = true;
  }
  new ResizeObserver(resize).observe(stageEl);
  controls.addEventListener('change', () => { dirty = true; });

  // Render loop
  function frame() {
    let moved = false;
    if (Math.abs(explodeTarget - explodeT) > 0.001) {
      explodeT += (explodeTarget - explodeT) * 0.14;
      moved = true;
    } else if (explodeT !== explodeTarget) {
      explodeT = explodeTarget;
      moved = true;
    }
    if (Math.abs(liftTarget - liftMm) > 0.1) {
      liftMm += (liftTarget - liftMm) * 0.16;
      moved = true;
    } else if (liftMm !== liftTarget) {
      liftMm = liftTarget;
      moved = true;
    }
    let pulseChanged = false;
    for (const m of upgEntries) {
      const u = m.userData;
      if (u.animSlide > 0.002) {
        u.animSlide *= 0.84;
        if (u.animSlide < 0.003) u.animSlide = 0;
        moved = true;
      }
      if (u.pulse > 0.005) {
        u.pulse *= 0.94;
        if (u.pulse < 0.008) u.pulse = 0;
        pulseChanged = true;
      }
    }
    if (moved) applyPositions();
    if (pulseChanged) applyVisuals();

    if (camGoalPos && camGoalTgt) {
      camera.position.lerp(camGoalPos, 0.11);
      controls.target.lerp(camGoalTgt, 0.11);
      if (camera.position.distanceTo(camGoalPos) < 2.0 && controls.target.distanceTo(camGoalTgt) < 1.5) {
        camera.position.copy(camGoalPos);
        controls.target.copy(camGoalTgt);
        camGoalPos = null;
        camGoalTgt = null;
      }
      controls.update();
      dirty = true;
    } else if (controls.update()) {
      dirty = true;
    }

    if (dirty) {
      renderer.render(scene, camera);
      dirty = false;
    }
    requestAnimationFrame(frame);
  }

  el.classList.add('cad-ready');
  resize();
  // Support direct deep links from embedded subsystem viewers: cad-3d.html?stage=T6&mod=M03 (or hash fallback)
  const rawParams = window.location.search ? window.location.search.slice(1) : (window.location.hash || '').replace(/^#/, '');
  const params = new URLSearchParams(rawParams);
  const reqStage = params.get('stage');
  const reqMod = params.get('mod');
  const targetIdx = reqStage ? stages.findIndex((s) => s.id.toUpperCase() === reqStage.toUpperCase()) : -1;
  if (targetIdx >= 0) {
    setStage(targetIdx, true).then(() => {
      if (reqMod && MOD_IDS.includes(reqMod.toUpperCase())) pickModule(reqMod.toUpperCase());
    });
  } else {
    applyState(false);
    glideTo('iso', true);
    if (reqMod && MOD_IDS.includes(reqMod.toUpperCase())) pickModule(reqMod.toUpperCase());
  }
  frame();
}
