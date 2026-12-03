// Lightweight, shared-WebGL-context interactive per-subsystem 3D CAD widget.
// Embed anywhere in the Handbook with:
//   <div class="cad-mini" data-module="M03" data-initial="R1" data-title="Compute core"></div>
// Uses ONE shared offscreen WebGLRenderer + ONE cached mesh fetch across the entire page so
// even 8+ embedded 3D subsystem viewers on upgrades.html or subsystems.html never hit browser
// WebGL context limits and consume 0% CPU when idle.
import * as THREE from 'three';

const MOD_COLOR = {
  M01: '#186b60', M02: '#9a542e', M03: '#2f5aa0', M04: '#7a4f9a',
  M05: '#8f6d10', M06: '#3f7a28', M07: '#55616b', M08: '#a83f3f',
};

const RUNG_PRESETS = {
  M01: [
    { key: 'R1',   label: 'Prototype (R1)',      stage: 'T0', note: '3 undrilled Ø200 mm wafers + 6+6 wired PZT-8 discs, bridge drivers & absorbers.' },
    { key: 'R1.5', label: 'U0 + PX-1 (R1.5)',    stage: 'T1', note: 'Self-made U0 acoustic phase kinoform + 3× DMLS 316L PX-1 phononic quiet seats.' },
    { key: 'R2',   label: '18-Port Spiral (R2)', stage: 'T7', note: '18-port golden-spiral Ø8 mm PZT-8 / opto-addressed laminae with rim ferrules.' },
    { key: 'R3',   label: 'X-1 Phoxonic (R3)',   stage: 'T8', note: 'Open-air satin-quartz ~10⁵-px X-1 phoxonic boundary plates — zero PZT wires or top glass.' },
    { key: 'T9',   label: 'Ø900 Scale-Up (T9)',  stage: 'T9', note: 'Ø900 mm X-1 phoxonic work floor & ceiling with 2 × 19 flush golden-spiral tri-field rings.' },
  ],
  M02: [
    { key: 'R1',   label: 'Copper FFC (R1)',     stage: 'T0', note: 'Rolling flexible copper umbilical, 18 spring pogo pins, and backplane bus blocks.' },
    { key: 'R2',   label: '12-Fiber Spine (R2)', stage: 'T3', note: '12-fibre 80 µm rolling ribbon (R = 28.5 mm, 5.19 dB margin) + static MCF/PCF harnesses.' },
    { key: 'R3',   label: 'Glass Bus (R3)',      stage: 'T8', note: 'Lift retired: uninterrupted monolithic fused-silica optical spine — zero cables, zero moving joints.' },
    { key: 'T9',   label: '10 kV + Optical (T9)', stage: 'T9', note: '16-channel monolithic fused-silica spine bus + 10 kV copper L2 energy-recapture torus.' },
  ],
  M03: [
    { key: 'R1',   label: 'RP2350B + M.2 (R1)',  stage: 'T0', note: 'RP2350B controller (59.5 / 60 kB SRAM) + M.2 Prime-Core compute card on backplane.' },
    { key: 'R1.5', label: '5.8 GHz RF Torus (R1.5)', stage: 'T2', note: 'Card 2A FPGA Mind/Verifier + Card 2B 6-layer Rogers RO4003C 12-node 5.8 GHz SIW toroidal Heart PCB.' },
    { key: 'R2',   label: 'φ-Annulus Core (R2)', stage: 'T6', note: 'Split Optical Core: 24-bulb golden-ratio 12-port Planar φ-Annular Torus (Heart) + Sb₂S₃/SiN Mind + WDM + Verifier.' },
    { key: 'R3',   label: 'Nested Toroids (R3)', stage: 'T8', note: 'Golden-ratio Nested Clifford/Hopf high-Q optical toroids + 18 EML prisms + permanent FPGA Verifier.' },
    { key: 'T9',   label: 'Diamond + Torus (T9)', stage: 'T9', note: 'Dual-Organ Core: Ø150 mm CVD-Diamond SAW×Waveguide Geodesic Mind inside R=155 mm Toroidal Heart Ring + Verifier Blade.' },
  ],
  M04: [
    { key: 'R1',   label: 'Reserved Bay (R1)',   stage: 'T0', note: 'Empty reserved plinth rear-right bay HDR141 (42 × 60 × 22.5 mm); host/flash stores .holo files.' },
    { key: 'R2',   label: 'K-1 Crystal / PCM (R2)', stage: 'T5', note: '1 cm³ Fe:LiNbO₃ angle-multiplexed crystal (500–1,600 pages) + passive Phase-Conjugate Mirror in DMLS Ti cradle.' },
    { key: 'R3',   label: '8-Crystal Vault (R3)', stage: 'T8', note: '8 cm³ petabit 3D holographic crystal rack + solid-state electro-optic steering roof inside HDR141.' },
    { key: 'T9',   label: 'Keeper Vault (T9)',   stage: 'T9', note: '8 cm³ Fe:LiNbO₃ petabit Keeper Vault optically bridged via PCM trunks to the Dual-Organ Core.' },
  ],
  M05: [
    { key: 'R1',   label: 'Passive Pinna (R1)',  stage: 'T0', note: 'Six matte-black passive SLA baffles with Pinna steps & clear windows behind the glass bore.' },
    { key: 'R1.5', label: 'Calibrated Pinna (R1.5)', stage: 'T1', note: '48-facet z-chirped Bragg Pinna acoustic relief tuned directly from in-chamber calibration.' },
    { key: 'R2',   label: 'SLM + TiO₂ Tiles (R2)', stage: 'T4', note: 'Six obsidian-sapphire fibre-fed SLM + TiO₂ metasurface projectors + head-crown cure light engine.' },
    { key: 'R3',   label: 'Open Alcove (R3)',    stage: 'T8', note: 'Curved obsidian-sapphire active programmable metasurface rear alcove (40 emitters, 250° open front).' },
    { key: 'T9',   label: 'Ø920 Alcove (T9)',    stage: 'T9', note: 'Curved obsidian-sapphire rear alcove carrying 24 flush arched tri-field apertures (220° open front).' },
  ],
  M06: [
    { key: 'R1',   label: 'DURAN Bucket (R1)',   stage: 'T0', note: 'Stock Ø250 × 5 mm waterproof lower DURAN bucket, bore plug, fill/drain line & 12 mm rim port.' },
    { key: 'R2',   label: '6-Sector Carousel (R2)', stage: 'T2', note: 'Coaxial 6-sector multi-species feedstock carousel + acoustic louver + "tubes without walls" guides.' },
    { key: 'R3',   label: 'CPA Reclaim Core (R3)', stage: 'T8', note: 'Closed-loop release & Coherent Perfect Absorption species-sorting rings + 6 quartz return canisters.' },
    { key: 'T9',   label: 'Flush Drawer (T9)',   stage: 'T9', note: 'Flush 350 × 350 × 180 mm porcelain-ceramic release drawer, coaxial species store & 1:3 DOOR rings.' },
  ],
  M07: [
    { key: 'R1',   label: 'Lift Chassis (R1)',   stage: 'T0', note: '17.08 kg brake-free CNC Al + PA12 chassis: brushless servo, 2 ball screws, 4 rails, belts, 240 mm stops.' },
    { key: 'R2',   label: 'Internal DMLS (R2)',  stage: 'T7', note: 'Internal DMLS AlSi10Mg topology-optimized head truss & Ti <50 mK thermal baffle inside the same Rev S shell.' },
    { key: 'R3',   label: 'Lift-Free C-Spine (R3)', stage: 'T8', note: 'Top glass cylinder and entire lift mechanism deleted: razor-slim cantilevered porcelain-ceramic C-spine (0 moving parts).' },
    { key: 'T9',   label: 'Cantilever Monolith (T9)', stage: 'T9', note: 'Ø1,240 mm chamfered ceramic plinth + lift-free cantilevered C-spine + 39 L / 8.2 MJ thermal quench annulus.' },
  ],
  M08: [
    { key: 'R1',   label: 'Switches & Cam (R1)', stage: 'T0', note: 'Direct-opening head-down safety interlock switch, plunger & bucket view camera.' },
    { key: 'R2',   label: 'Load Cells + Fiber (R2)', stage: 'T3', note: '4 DMLS Ti plinth balance load-cell feet + 12 fibre interferometry heads & live loop-break interlock.' },
    { key: 'R3',   label: 'Optical Curtain (R3)', stage: 'T8', note: 'Flush open-alcove optical safety light curtain & tomography bezel + 4× 1 mg precision balance feet.' },
    { key: 'T9',   label: '1 mg Feet + Rim (T9)', stage: 'T9', note: '3 brushed-titanium 1 mg precision balance feet (test S1) + Ø920 mm open-alcove optical safety curtain rim.' },
  ],
};

function el(tag, text, attrs) {
  const n = document.createElement(tag);
  if (text != null) n.textContent = text;
  if (attrs) for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  return n;
}

// Convert CAD (x, y, z_up) -> Three.js (x, z_up, -y)
function cadToThreeBuf(rawPos) {
  const pos = new Float32Array(rawPos.length);
  for (let i = 0; i < rawPos.length; i += 3) {
    pos[i] = rawPos[i];
    pos[i + 1] = rawPos[i + 2];
    pos[i + 2] = -rawPos[i + 1];
  }
  return pos;
}

function parseGeoms(meta, buf) {
  const rawPos = new Float32Array(buf, 0, meta.counts.vertices * 3);
  const idx = new Uint32Array(buf, rawPos.byteLength, meta.counts.indices);
  const pos = cadToThreeBuf(rawPos);
  const geoms = new Map();
  for (const p of meta.parts) {
    const [vo, vc] = p.vert;
    const [to, tc] = p.tri;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos.subarray(vo * 3, (vo + vc) * 3), 3));
    const localIdx = new Uint32Array(tc * 3);
    for (let k = 0; k < tc * 3; k++) localIdx[k] = idx[to * 3 + k] - vo;
    g.setIndex(new THREE.BufferAttribute(localIdx, 1));
    g.computeVertexNormals();
    g.computeBoundingBox();
    geoms.set(p.id, g);
  }
  return geoms;
}

let sharedCache = null;
function loadShared(base) {
  if (sharedCache) return sharedCache;
  sharedCache = (async () => {
    const getJ = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(u); return r.json(); });
    const getB = (u) => fetch(u).then((r) => { if (!r.ok) throw new Error(u); return r.arrayBuffer(); });
    const [timeline, modules, deskMeta, deskBuf, upgMeta, upgBuf, barMeta, barBuf] = await Promise.all([
      getJ(base + 'timeline.json'),
      getJ(base + 'modules.json'),
      getJ(base + 'desktop.json'),
      getB(base + 'desktop.bin'),
      getJ(base + 'upgrades.json'),
      getB(base + 'upgrades.bin'),
      getJ(base + 'ultimate_barrel.json'),
      getB(base + 'ultimate_barrel.bin'),
    ]);
    return {
      timeline,
      modules,
      deskMeta,
      upgMeta,
      barMeta,
      deskGeoms: parseGeoms(deskMeta, deskBuf),
      upgGeoms: parseGeoms(upgMeta, upgBuf),
      barGeoms: parseGeoms(barMeta, barBuf),
    };
  })();
  return sharedCache;
}

// One single shared offscreen WebGLRenderer for the entire page (0 context-limit issues!)
let sharedRenderer = null;
function getRenderer() {
  if (sharedRenderer) return sharedRenderer;
  const r = new THREE.WebGLRenderer({ antialias: true, alpha: false, preserveDrawingBuffer: true });
  r.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  r.setClearColor(0xf4f5f0, 1);
  r.toneMapping = THREE.ACESFilmicToneMapping;
  r.toneMappingExposure = 1.06;
  sharedRenderer = r;
  return r;
}

function makeMaterial(p, matsMap) {
  const mInfo = (matsMap && matsMap[p.matKey || p.material]) || null;
  let colHex = 0x8a9599;
  let op = p.opacity != null ? p.opacity : 1.0;
  let rough = 0.42;
  let met = 0.25;
  let emis = 0.0;
  if (mInfo && mInfo.color) {
    colHex = new THREE.Color(mInfo.color[0], mInfo.color[1], mInfo.color[2]);
    op = mInfo.opacity != null ? mInfo.opacity : op;
    rough = mInfo.roughness != null ? mInfo.roughness : rough;
    met = mInfo.metalness != null ? mInfo.metalness : met;
    emis = mInfo.emissive || 0;
  } else if (p.color) {
    colHex = new THREE.Color(p.color[0], p.color[1], p.color[2]);
  }
  const c = colHex instanceof THREE.Color ? colHex : new THREE.Color(colHex);
  const isGlass = op < 0.55 && !p.keepout;
  return {
    mat: new THREE.MeshStandardMaterial({
      color: c.clone(),
      roughness: rough,
      metalness: met,
      transparent: op < 0.99 || !!p.keepout,
      opacity: p.keepout ? 0.28 : op,
      depthWrite: !(op < 0.99 || !!p.keepout),
      emissive: emis > 0 ? c.clone() : new THREE.Color(0x000000),
      emissiveIntensity: emis * 1.4,
      side: THREE.DoubleSide,
    }),
    baseColor: c.clone(),
    baseOpacity: p.keepout ? 0.28 : op,
    baseEmis: emis > 0 ? c.clone() : new THREE.Color(0x000000),
    baseEmisInt: emis * 1.4,
    isGlass,
  };
}

class MiniWidget {
  constructor(elHost) {
    this.host = elHost;
    this.mod = elHost.dataset.module || 'M03';
    this.presets = RUNG_PRESETS[this.mod] || RUNG_PRESETS.M03;
    this.rung = elHost.dataset.initial || this.presets[0].key;
    if (!this.presets.some((x) => x.key === this.rung)) this.rung = this.presets[0].key;
    this.showContext = elHost.dataset.context === 'true';
    this.mfgMode = false;
    this.base = elHost.dataset.cadBase || '../assets/cad/';
    this.visible = false;
    this.ready = false;
    this.dirty = false;
    this.hoverMesh = null;

    // Orbit state (spherical around target)
    this.target = new THREE.Vector3(0, 200, 0);
    this.radius = 600;
    this.theta = Math.PI * 0.24;
    this.phi = Math.PI * 0.34;
    this.defaultView = { target: this.target.clone(), radius: this.radius, theta: this.theta, phi: this.phi };

    this.scene = new THREE.Scene();
    this.scene.background = new THREE.Color(0xf4f5f0);
    const hemi = new THREE.HemisphereLight(0xfffdf8, 0xc9d2cc, 0.95);
    const key = new THREE.DirectionalLight(0xfff9f0, 1.35);
    key.position.set(800, 1200, 900);
    const fill = new THREE.DirectionalLight(0xdceaf5, 0.65);
    fill.position.set(-900, 700, -700);
    this.scene.add(hemi, key, fill);

    this.camera = new THREE.PerspectiveCamera(34, 16 / 10, 1, 12000);
    this.rootGroup = new THREE.Group();
    this.scene.add(this.rootGroup);
    this.activeMeshes = [];

    this.buildDOM();
  }

  buildDOM() {
    const col = MOD_COLOR[this.mod] || '#186b60';
    this.host.style.setProperty('--mc', col);
    this.host.replaceChildren();

    const head = el('div', null, { class: 'cmini-head' });
    const titleWrap = el('div', null, { class: 'cmini-title' });
    titleWrap.append(
      el('span', this.mod, { class: 'cmini-chip' }),
      el('strong', this.host.dataset.title || `${this.mod} interactive 3D CAD`),
    );
    this.deltaBadge = el('span', 'Loading 3D…', { class: 'cmini-delta' });
    this.fullLink = el('a', 'Full 3D timeline ↗', { class: 'cmini-link', href: 'cad-3d.html' });
    const rightMeta = el('div', null, { class: 'cmini-meta-right' });
    rightMeta.append(this.deltaBadge, this.fullLink);
    head.append(titleWrap, rightMeta);

    const bar = el('div', null, { class: 'cmini-bar' });
    const tabs = el('div', null, { class: 'cmini-tabs', role: 'tablist', 'aria-label': `${this.mod} upgrade stages` });
    this.tabBtns = [];
    for (const pr of this.presets) {
      const b = el('button', pr.label, {
        type: 'button', class: 'cmini-tab', role: 'tab',
        'aria-selected': String(pr.key === this.rung),
      });
      b.addEventListener('click', () => { this.setRung(pr.key); });
      tabs.append(b);
      this.tabBtns.push({ key: pr.key, btn: b });
    }
    const tools = el('div', null, { class: 'cmini-tools' });
    const ctxLbl = el('label', null, { class: 'cmini-chk' });
    this.ctxBox = el('input', null, { type: 'checkbox' });
    this.ctxBox.checked = this.showContext;
    this.ctxBox.addEventListener('change', () => {
      this.showContext = this.ctxBox.checked;
      this.rebuildScene(false);
    });
    ctxLbl.append(this.ctxBox, document.createTextNode(' Ghost machine'));

    this.mfgBtn = el('button', 'Mfg colors', { type: 'button', class: 'cmini-btn', 'aria-pressed': 'false' });
    this.mfgBtn.addEventListener('click', () => {
      this.mfgMode = !this.mfgMode;
      this.mfgBtn.setAttribute('aria-pressed', String(this.mfgMode));
      this.applyColors();
      this.requestDraw();
    });
    const resetBtn = el('button', 'Reset', { type: 'button', class: 'cmini-btn' });
    resetBtn.addEventListener('click', () => {
      this.target.copy(this.defaultView.target);
      this.radius = this.defaultView.radius;
      this.theta = this.defaultView.theta;
      this.phi = this.defaultView.phi;
      this.requestDraw();
    });
    tools.append(ctxLbl, this.mfgBtn, resetBtn);
    bar.append(tabs, tools);

    this.stageWrap = el('div', null, { class: 'cmini-stage' });
    this.canvas = el('canvas', null, { class: 'cmini-canvas', 'aria-label': `Interactive 3D view of ${this.mod}` });
    this.tip = el('div', null, { class: 'cmini-tip', hidden: '' });
    this.hint = el('span', 'Drag to orbit · Scroll to zoom · Switch tabs to compare Prototype vs. Upgraded', { class: 'cmini-hint' });
    this.stageWrap.append(this.canvas, this.tip, this.hint);

    this.foot = el('div', null, { class: 'cmini-foot' });
    this.host.append(head, bar, this.stageWrap, this.foot);

    this.bindInput();
  }

  bindInput() {
    let dragging = false, lx = 0, ly = 0;
    const ray = new THREE.Raycaster();
    const ndc = new THREE.Vector2();

    this.canvas.addEventListener('pointerdown', (e) => {
      dragging = true; lx = e.clientX; ly = e.clientY;
      this.canvas.setPointerCapture(e.pointerId);
      this.tip.hidden = true;
    });
    this.canvas.addEventListener('pointerup', (e) => {
      dragging = false;
      try { this.canvas.releasePointerCapture(e.pointerId); } catch (_) {}
    });
    this.canvas.addEventListener('pointermove', (e) => {
      if (dragging) {
        const dx = e.clientX - lx, dy = e.clientY - ly;
        lx = e.clientX; ly = e.clientY;
        this.theta -= dx * 0.0085;
        this.phi = Math.max(0.12, Math.min(Math.PI - 0.12, this.phi - dy * 0.0085));
        this.requestDraw();
        return;
      }
      if (!this.ready || !this.activeMeshes.length) return;
      const rect = this.canvas.getBoundingClientRect();
      ndc.set(((e.clientX - rect.left) / rect.width) * 2 - 1, -((e.clientY - rect.top) / rect.height) * 2 + 1);
      this.updateCamera();
      ray.setFromCamera(ndc, this.camera);
      const hits = ray.intersectObjects(this.activeMeshes, false);
      const hit = hits.find((h) => !h.object.userData.ghost && !h.object.userData.isGlass) || hits.find((h) => !h.object.userData.ghost);
      const m = hit ? hit.object : null;
      if (m !== this.hoverMesh) {
        this.hoverMesh = m;
        this.applyColors();
        this.requestDraw();
      }
      if (!m) { this.tip.hidden = true; return; }
      const p = m.userData.part;
      const proc = this.procById && this.procById[p.process];
      this.tip.hidden = false;
      this.tip.replaceChildren(
        el('strong', p.name),
        el('small', `${p.module} · ${p.rung || 'R1'}` + (proc ? ` · ${proc.short}` : '')),
      );
      this.tip.style.left = Math.min(e.clientX - rect.left + 12, rect.width - 210) + 'px';
      this.tip.style.top = Math.min(e.clientY - rect.top + 12, rect.height - 60) + 'px';
    });
    this.canvas.addEventListener('pointerleave', () => {
      this.tip.hidden = true;
      if (this.hoverMesh) { this.hoverMesh = null; this.applyColors(); this.requestDraw(); }
    });
    this.canvas.addEventListener('wheel', (e) => {
      e.preventDefault();
      const factor = Math.exp(e.deltaY * 0.0012);
      this.radius = Math.max(45, Math.min(6000, this.radius * factor));
      this.requestDraw();
    }, { passive: false });
  }

  async init() {
    if (this.ready || this.loading) return;
    this.loading = true;
    try {
      this.data = await loadShared(this.base);
      this.procById = Object.fromEntries((this.data.timeline.manufacturing_processes || []).map((p) => [p.id, p]));
      this.ready = true;
      this.rebuildScene(true);
    } catch (err) {
      this.deltaBadge.textContent = '3D unavailable';
      console.error('cad-mini load error:', err);
    }
  }

  setRung(key) {
    this.rung = key;
    for (const t of this.tabBtns) t.btn.setAttribute('aria-selected', String(t.key === key));
    if (this.ready) this.rebuildScene(true);
  }

  rebuildScene(reframe) {
    while (this.rootGroup.children.length) {
      const ch = this.rootGroup.children.pop();
      if (ch.material) ch.material.dispose();
    }
    this.activeMeshes = [];
    this.hoverMesh = null;

    const { timeline, deskMeta, upgMeta, barMeta, deskGeoms, upgGeoms, barGeoms } = this.data;
    const preset = this.presets.find((x) => x.key === this.rung) || this.presets[0];
    const stObj = timeline.stages.find((s) => s.id === preset.stage) || timeline.stages[0];
    const rep = timeline.replace_rules || {};

    this.fullLink.setAttribute('href', `cad-3d.html?stage=${preset.stage}&mod=${this.mod}`);

    // Compute live complexity text from timeline.complexity
    const compMod = timeline.complexity && timeline.complexity.modules && timeline.complexity.modules[this.mod];
    const r1Stat = compMod && compMod.R1;
    const curStat = compMod && compMod[this.rung];
    if (curStat && r1Stat) {
      let txt = `${curStat.parts} part${curStat.parts === 1 ? '' : 's'} · ${curStat.moving} moving`;
      if (this.rung !== 'R1' && r1Stat.parts > 0 && curStat.parts < r1Stat.parts) {
        const pct = Math.round((1 - curStat.parts / r1Stat.parts) * 100);
        txt += ` (−${pct}% vs R1)`;
      }
      this.deltaBadge.textContent = txt;
    } else {
      this.deltaBadge.textContent = preset.label;
    }
    this.foot.textContent = preset.note;

    const modStates = stObj.module_states;
    const isBarrel = this.rung === 'T9';
    // Automatically show faint machine context when inspecting the empty HDR141 bay at M04 R1
    const autoGhost = this.showContext || (this.mod === 'M04' && this.rung === 'R1');

    const focusBox = new THREE.Box3();
    const addMesh = (p, geom, matsMap, isTarget) => {
      if (!geom) return;
      const info = makeMaterial(p, matsMap);
      const mesh = new THREE.Mesh(geom, info.mat);
      mesh.userData = {
        part: p,
        ghost: !isTarget,
        baseColor: info.baseColor,
        baseOpacity: info.baseOpacity,
        baseEmis: info.baseEmis,
        baseEmisInt: info.baseEmisInt,
        isGlass: info.isGlass,
      };
      this.rootGroup.add(mesh);
      this.activeMeshes.push(mesh);
      if (isTarget) {
        const bb = geom.boundingBox;
        if (bb) focusBox.union(bb);
      }
    };

    if (isBarrel) {
      for (const p of barMeta.parts) {
        const isTarget = p.module === this.mod;
        if (!isTarget && !autoGhost) continue;
        addMesh(p, barGeoms.get(p.id), barMeta.materials, isTarget);
      }
    } else {
      // For M03 R1.5/R2/R3 isolated view, focus on the plinth HDR140 compute core (exclude front console screen tiles unless Ghost is on)
      const focusPlinthM03 = this.mod === 'M03' && this.rung !== 'R1';
      for (const p of deskMeta.parts) {
        if (p.keepout) {
          if (this.mod === 'M04' && this.rung === 'R1' && p.id.includes('k1-crystal-bay')) {
            addMesh(p, deskGeoms.get(p.id), null, true);
          }
          continue;
        }
        const m = p.module;
        const curR = modStates[m] || 'R1';
        const replaced = (rep[m] && rep[m][curR] || []).some((pref) => p.id.includes(pref));
        if (replaced) continue;
        let isTarget = m === this.mod;
        if (focusPlinthM03 && isTarget && p.assembly === 'console') isTarget = false;
        if (!isTarget && !autoGhost) continue;
        addMesh(p, deskGeoms.get(p.id), null, isTarget);
      }
      for (const p of upgMeta.parts) {
        const m = p.module;
        const curR = modStates[m] || 'R1';
        const active = (p.rung === curR) || (p.rung === 'R2_feet' && curR === 'R2');
        if (!active) continue;
        const isTarget = m === this.mod;
        if (!isTarget && !autoGhost) continue;
        addMesh(p, upgGeoms.get(p.id), upgMeta.materials, isTarget);
      }
    }

    this.applyColors();

    if (reframe && !focusBox.isEmpty()) {
      const center = new THREE.Vector3();
      const size = new THREE.Vector3();
      focusBox.getCenter(center);
      focusBox.getSize(size);
      const maxDim = Math.max(size.x, size.y, size.z, 32);
      const dist = maxDim * 1.92;
      this.target.copy(center);
      this.radius = dist;
      // Pick ideal framing angles per module so plinth planar boards look steeply downward & alcove faces front-3/4!
      if ((this.mod === 'M03' || this.mod === 'M04') && this.rung !== 'T9') {
        this.theta = Math.PI * 0.22;
        this.phi = Math.PI * 0.24; // steep top-down 3/4 to show RF rings, 24-bulb phi-annulus, & K-1 crystal clearly!
      } else if (this.mod === 'M03' && this.rung === 'T9') {
        this.theta = Math.PI * 0.26;
        this.phi = Math.PI * 0.30;
      } else if (this.mod === 'M02') {
        this.theta = Math.PI * 0.72;
        this.phi = Math.PI * 0.38;
      } else {
        this.theta = Math.PI * 0.22;
        this.phi = Math.PI * 0.35;
      }
      this.defaultView = { target: this.target.clone(), radius: this.radius, theta: this.theta, phi: this.phi };
    }
    this.requestDraw();
  }

  applyColors() {
    for (const m of this.activeMeshes) {
      const u = m.userData;
      const p = u.part;
      if (u.ghost) {
        m.material.color.setHex(0xb8c1bd);
        m.material.opacity = 0.07;
        m.material.transparent = true;
        m.material.depthWrite = false;
        m.material.emissive.setHex(0x000000);
        m.material.emissiveIntensity = 0;
        continue;
      }
      if (this.mfgMode && this.procById && this.procById[p.process]) {
        m.material.color.set(this.procById[p.process].color);
      } else {
        m.material.color.copy(u.baseColor);
      }
      m.material.opacity = u.baseOpacity;
      m.material.transparent = u.baseOpacity < 0.99;
      m.material.depthWrite = !(u.baseOpacity < 0.99);
      if (m === this.hoverMesh) {
        m.material.emissive.setHex(0x1f8273);
        m.material.emissiveIntensity = 0.55;
      } else {
        m.material.emissive.copy(u.baseEmis);
        m.material.emissiveIntensity = u.baseEmisInt;
      }
    }
  }

  updateCamera() {
    const sinP = Math.sin(this.phi);
    this.camera.position.set(
      this.target.x + this.radius * sinP * Math.cos(this.theta),
      this.target.y + this.radius * Math.cos(this.phi),
      this.target.z + this.radius * sinP * Math.sin(this.theta),
    );
    this.camera.lookAt(this.target);
    this.camera.updateMatrixWorld();
  }

  requestDraw() {
    this.dirty = true;
    scheduleRender();
  }

  renderNow() {
    if (!this.ready || !this.visible) return;
    const cssW = this.stageWrap.clientWidth || 560;
    const cssH = this.stageWrap.clientHeight || 300;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const pw = Math.round(cssW * dpr);
    const ph = Math.round(cssH * dpr);
    if (this.canvas.width !== pw || this.canvas.height !== ph) {
      this.canvas.width = pw;
      this.canvas.height = ph;
    }
    const renderer = getRenderer();
    renderer.setSize(cssW, cssH, false);
    this.camera.aspect = cssW / cssH;
    this.camera.updateProjectionMatrix();
    this.updateCamera();
    renderer.render(this.scene, this.camera);

    const ctx = this.canvas.getContext('2d');
    ctx.clearRect(0, 0, pw, ph);
    ctx.drawImage(renderer.domElement, 0, 0, pw, ph);
    this.dirty = false;
  }
}

const widgets = [];
let rafPending = false;
function scheduleRender() {
  if (rafPending) return;
  rafPending = true;
  requestAnimationFrame(() => {
    rafPending = false;
    for (const w of widgets) {
      if (w.visible && w.dirty && w.ready) w.renderNow();
    }
  });
}

const nodes = Array.from(document.querySelectorAll('.cad-mini'));
if (nodes.length) {
  const io = new IntersectionObserver((entries) => {
    for (const ent of entries) {
      const w = ent.target._cadMini;
      if (!w) continue;
      w.visible = ent.isIntersecting;
      if (w.visible) {
        if (!w.ready) w.init();
        else w.requestDraw();
      }
    }
  }, { rootMargin: '240px 0px' });

  const ro = new ResizeObserver(() => {
    for (const w of widgets) if (w.visible && w.ready) w.requestDraw();
  });

  for (const node of nodes) {
    const w = new MiniWidget(node);
    node._cadMini = w;
    widgets.push(w);
    io.observe(node);
    ro.observe(w.stageWrap);
  }
}
