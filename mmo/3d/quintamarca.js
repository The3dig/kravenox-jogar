// =====================================================================
//  ✴️ CATACUMBA DA QUINTA MARCA (surpresa para o Rone, 21/12/2026)
//  Do livro Reino Quebrado II, caps. 1-2 ("A Cidade sem Nome" e
//  "O Irmão que Morreu"): os túneis sob a Cidade sem Nome, a porta
//  enorme de pedra negra com a quinta marca, a inscrição "Aqui repousa
//  aquilo que não deveria ter sido criado", a sala circular, Erya
//  esperando ("Você demorou.") e o falso Thornox de coroa de ossos,
//  que antecipa cada golpe: o alvo é a coroa, e vencer é libertar.
//
//  Seis faixas de nível, escolhidas no pregoeiro da Central das
//  Masmorras do Limiar: 1-50 Túneis Antigos, 51-100 Luz, 101-150
//  Sombra, 151-200 Memória, 201-250 Vazio, 251-300 Escolha (chefe).
//  Sala solo fora do mapa (x=2400, z=TZ), no molde de jogos.js:
//  reversível removendo este arquivo do index.html e as 2 linhas
//  marcadas em central.js. Não mexe em contas, save (só o contador
//  do baú em P.dgSemana.quintamarca, que já salva), economia nem
//  colisão existente. Sem ossário: parede de caveiras é só das
//  Catacumbas do Ossário; aqui a pedra negra é lisa e os símbolos
//  gravados (luz, sombra, memória, Vazio, escolha) acendem por faixa.
// =====================================================================
'use strict';
const QuintaMarca = (() => {
  if (typeof MASMORRAS === 'undefined' || typeof ZONAS_EXTRA === 'undefined') return null;
  const LIM = typeof Catacumba !== 'undefined' && Catacumba && Catacumba.LIM ? Catacumba.LIM : { x: 2080, z: 1700 };
  const num = n => Math.round(n).toLocaleString('pt-BR');
  const mmss = s => { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const salvar = () => { try { save(); } catch (e) { } };
  const C = { zona: 'quintamarca', x: 2400, r: 44, nome: 'Catacumba da Quinta Marca', icone: '✴️', musica: 'semNome', portal: { x: 100, z: -40 }, cor: 0xf2c86a, css: '#f2c86a' };
  const TEMPO = 15 * 60, BAUS_DIA = 2;

  // ---------------- as seis faixas (tema visual + monstros de cada símbolo)
  // tipos/mini: modelos que já existem no jogo (base), com nome e escala daqui.
  const FAIXAS = [
    { min: 1, max: 50, nome: 'Túneis Antigos', sim: 'tunel', cor: 0xd8b878, css: '#d8b878', fog: 0x14101c, hemi: [0xcfc0a8, 0x2a2018, 0.95], luz: 0xffc878, tochas: 1,
      tipos: [['qm_serpe_tunel', 'Serpe dos Túneis', 'serpe'], ['qm_besouro_tunel', 'Besouro de Pedra Negra', 'besouro'], ['qm_raiz_tunel', 'Raiz dos Túneis', 'raizNegra']],
      mini: ['qm_guardiao_tunel', 'Guardião dos Túneis Antigos', 'guardiao'],
      erya: 'Você demorou. Os túneis lembram de você, mesmo que você não lembre deles.' },
    { min: 51, max: 100, nome: 'Luz', sim: 'luz', cor: 0xffe9a0, css: '#ffe9a0', fog: 0x2a2114, hemi: [0xffe8c0, 0x3a2a18, 1.25], luz: 0xffd98a, tochas: 1,
      tipos: [['qm_lume_luz', 'Lume da Primeira Luz', 'lumeErrante'], ['qm_fragmento_luz', 'Fragmento de Luz', 'esfera'], ['qm_cristal_luz', 'Cristal da Luz', 'cristalVivo']],
      mini: ['qm_guardiao_luz', 'Guardião da Luz', 'guardiaoBranco'],
      erya: 'A luz não pergunta quem você é. Ela só mostra. Cuidado com o que ela mostra.' },
    { min: 101, max: 150, nome: 'Sombra', sim: 'sombra', cor: 0x8a7aff, css: '#a894ff', fog: 0x0c0a18, hemi: [0x8a84c8, 0x14102a, 0.8], luz: 0x9a86ff, tochas: 0.55,
      tipos: [['qm_sombra', 'Sombra da Quinta Marca', 'sombraVale'], ['qm_sussurro_sombra', 'Sussurro da Sombra', 'sussurro'], ['qm_dama_sombra', 'Dama da Sombra', 'damaSemOlhos']],
      mini: ['qm_guardiao_sombra', 'Guardião da Sombra', 'sentinelaSubmersa'],
      erya: 'A sombra dele já passou por aqui. Ela anda antes dele, como um aviso.' },
    { min: 151, max: 200, nome: 'Memória', sim: 'memoria', cor: 0x7ad8e8, css: '#7ad8e8', fog: 0x0e1a22, hemi: [0xa8d8e8, 0x16242e, 0.95], luz: 0x8ad8f0, tochas: 0.8,
      tipos: [['qm_memoria', 'Memória da Cidade sem Nome', 'memoria'], ['qm_memoria_afogada', 'Memória Afogada da Marca', 'memoriaAfogada'], ['qm_eco_memoria', 'Eco da Memória', 'ecoCidade']],
      mini: ['qm_soldado_memoria', 'Soldado da Memória', 'soldadoMemoria'],
      erya: 'Eu lembro de quando vocês ainda não existiam. Não tenha medo de lembrar também.' },
    { min: 201, max: 250, nome: 'Vazio', sim: 'vazio', cor: 0xb070ff, css: '#c890ff', fog: 0x08060f, hemi: [0x6a5a9a, 0x0c0818, 0.68], luz: 0xa070ff, tochas: 0,
      tipos: [['qm_eco_vazio', 'Eco do Vazio', 'ecoCinza'], ['qm_sentinela_vazio', 'Sentinela do Vazio', 'sentinelaMuralha'], ['qm_larva_vazio', 'Larva do Vazio', 'larvaAbismo']],
      mini: ['qm_guardiao_vazio', 'Guardião do Vazio', 'cataGuardiao'],
      erya: 'As tochas apagam quando ele está perto. Não é o vento. Nunca foi o vento.' },
    { min: 251, max: 300, nome: 'Escolha', sim: 'escolha', cor: 0xf2c86a, css: '#f2c86a', fog: 0x100a14, hemi: [0xd8c8a8, 0x1c1220, 0.9], luz: 0xf2c86a, tochas: 0.4,
      tipos: [['qm_guarda_escolha', 'Guarda da Escolha', 'guardaEspinhos'], ['qm_sombra_escolha', 'Sombra da Escolha', 'sombraVale'], ['qm_lume_escolha', 'Lume da Escolha', 'lumeErrante']],
      mini: null,
      erya: 'Ele não é o Thornox. É o que acontece quando ninguém consegue salvá-lo. Quebre a coroa, não ele.' },
  ];
  const SIMBOLOS = ['luz', 'sombra', 'memoria', 'vazio', 'escolha'];
  const SIM_NOME = { tunel: 'os Túneis', luz: 'a Luz', sombra: 'a Sombra', memoria: 'a Memória', vazio: 'o Vazio', escolha: 'a Escolha' };

  // ---------------- escala por nível (âncoras do próprio jogo: campo, Catacumbas e Fendas)
  // [nível, vida, ataque, defesa, créditos] do monstro comum; interpolação logarítmica.
  const ANC = [[1, 50, 7, 0, 4], [10, 300, 24, 8, 25], [25, 2200, 85, 22, 90], [50, 9000, 180, 58, 300], [75, 22000, 350, 100, 520],
    [100, 55000, 540, 150, 850], [115, 900000, 3200, 300, 3200], [140, 4200000, 10500, 420, 7000], [175, 6500000, 15000, 500, 8500],
    [200, 9000000, 20000, 550, 10000], [250, 11500000, 25000, 630, 12500], [300, 14000000, 30000, 700, 15000]];
  function escala(L) {
    L = Math.max(1, Math.min(300, L));
    let a = ANC[0], b = ANC[ANC.length - 1];
    for (let i = 0; i < ANC.length - 1; i++) if (L >= ANC[i][0] && L <= ANC[i + 1][0]) { a = ANC[i]; b = ANC[i + 1]; break; }
    const t = b[0] === a[0] ? 0 : (Math.log(L) - Math.log(a[0])) / (Math.log(b[0]) - Math.log(a[0]));
    const lg = (x, y) => Math.exp(Math.log(Math.max(1, x)) + (Math.log(Math.max(1, y)) - Math.log(Math.max(1, x))) * t);
    return { hp: Math.round(lg(a[1], b[1])), atk: Math.round(lg(a[2], b[2])), def: Math.round(a[3] + (b[3] - a[3]) * t), zeny: Math.round(lg(a[4], b[4])) };
  }

  // ---------------- modelos próprios: Thornox Coroado e os cristais da coroa
  // O único osso é a coroa (livro II, cap. 1): o resto é armadura negra e luz negra.
  function modeloThornox(r) {
    const g = new THREE.Group(); r.g.add(g); r.corpo = g;
    const arm = new THREE.MeshPhongMaterial({ color: 0x17141f, specular: 0x8a7ac8, shininess: 55 });
    const arm2 = new THREE.MeshPhongMaterial({ color: 0x241e33, specular: 0xb09aff, shininess: 70 });
    const ouro = new THREE.MeshPhongMaterial({ color: 0xc8a050, specular: 0xfff0c0, shininess: 85 });
    const osso = new THREE.MeshPhongMaterial({ color: 0xe6dcc4, specular: 0xfff8e0, shininess: 25 });
    const capaM = new THREE.MeshLambertMaterial({ color: 0x120e1c, side: THREE.DoubleSide });
    r.mats.push(arm, arm2, ouro, osso, capaM);
    const add = (geo, mat, x, y, z, pai = g) => { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.castShadow = true; pai.add(o); return o; };
    /* saia da armadura e tronco afunilado (lathe: nada de caixa chapada) */
    add(new THREE.CylinderGeometry(0.52, 0.95, 1.5, 20, 1, true), arm2, 0, 0.75, 0);
    add(new THREE.LatheGeometry([[0.01, 1.35], [0.5, 1.4], [0.58, 1.95], [0.66, 2.5], [0.6, 2.95], [0.38, 3.2], [0.01, 3.28]].map(([x, y]) => new THREE.Vector2(x, y)), 24), arm, 0, 0, 0);
    add(new THREE.TorusGeometry(0.56, 0.055, 8, 28).rotateX(Math.PI / 2), ouro, 0, 1.48, 0);          /* cinto */
    const peito = add(new THREE.OctahedronGeometry(0.17), new THREE.MeshBasicMaterial({ color: 0xb070ff, toneMapped: false }), 0, 2.55, 0.6); peito.scale.set(0.8, 1.5, 0.5); r.peito = peito;
    for (const s of [-1, 1]) {   /* ombreiras em concha e braços articulados */
      const om = add(new THREE.SphereGeometry(0.42, 18, 12), arm2, s * 0.72, 3.02, 0); om.scale.set(1.15, 0.72, 1.15);
      add(new THREE.TorusGeometry(0.4, 0.045, 6, 22).rotateX(Math.PI / 2.4), ouro, s * 0.74, 2.92, 0);
      const br = new THREE.Group(); br.position.set(s * 0.78, 2.9, 0); g.add(br);
      add(new THREE.CapsuleGeometry(0.16, 0.72, 4, 12), arm, 0, -0.5, 0, br);
      add(new THREE.SphereGeometry(0.17, 12, 10), arm2, 0, -1.02, 0.04, br);                            /* mão de manopla */
      br.rotation.z = s * 0.22; (r.bracos = r.bracos || []).push(br);
    }
    /* espada negra na mão direita */
    const esp = new THREE.Group(); esp.position.set(0, -1.05, 0.1); esp.rotation.x = 0.5; r.bracos[1].add(esp);
    add(new THREE.CylinderGeometry(0.045, 0.045, 0.42, 8), ouro, 0, 0.1, 0, esp);
    add(new THREE.BoxGeometry(0.42, 0.07, 0.1), ouro, 0, 0.34, 0, esp);
    const lam = add(new THREE.CylinderGeometry(0.001, 0.09, 1.9, 4), new THREE.MeshPhongMaterial({ color: 0x2a2438, specular: 0xc8b8ff, shininess: 95, flatShading: true }), 0, 1.3, 0, esp); lam.scale.z = 0.32;
    /* cabeça: elmo negro, visor e olhos sem luz (livro: "já não tinha luz nos olhos") */
    add(new THREE.CylinderGeometry(0.2, 0.26, 0.3, 14), arm2, 0, 3.32, 0);
    const cab = add(new THREE.SphereGeometry(0.34, 22, 16), arm, 0, 3.68, 0); cab.scale.set(0.92, 1.12, 0.98);
    add(new THREE.CylinderGeometry(0.36, 0.4, 0.34, 18, 1, true, -0.9, 1.8), arm2, 0, 3.6, 0.02);       /* viseira */
    const olhoM = new THREE.MeshBasicMaterial({ color: 0x7a4aff, toneMapped: false });
    for (const s of [-1, 1]) { const o = add(new THREE.SphereGeometry(0.045, 10, 8), olhoM, s * 0.13, 3.72, 0.3); o.scale.set(1.6, 0.7, 0.5); }
    /* 👑 a coroa de ossos: aro e pontas de osso pálido, pulsando (o único osso dele) */
    const coroa = new THREE.Group(); coroa.position.y = 4.02; coroa.rotation.x = -0.1; g.add(coroa); r.coroa = coroa;
    add(new THREE.TorusGeometry(0.34, 0.07, 8, 26).rotateX(Math.PI / 2), osso, 0, 0, 0, coroa);
    for (let k = 0; k < 7; k++) { const a = k / 7 * TAU, alt = 0.42 + (k % 2) * 0.22;
      const p = add(new THREE.ConeGeometry(0.075, alt, 7), osso, Math.sin(a) * 0.34, alt / 2 + 0.04, Math.cos(a) * 0.34, coroa);
      p.rotation.set(Math.cos(a) * 0.22, 0, -Math.sin(a) * 0.22); }
    const gema = add(new THREE.OctahedronGeometry(0.11), new THREE.MeshBasicMaterial({ color: 0xb070ff, toneMapped: false }), 0, 0.16, 0.36, coroa); r.gema = gema;
    /* capa longa atrás, com barra dourada */
    const capa = add(new THREE.CylinderGeometry(0.62, 1.25, 3.1, 20, 1, true, Math.PI * 0.62, Math.PI * 0.76), capaM, 0, 1.85, -0.12);
    add(new THREE.TorusGeometry(1.22, 0.035, 6, 24, Math.PI * 0.76).rotateX(Math.PI / 2), ouro, 0, 0.32, -0.12).rotation.z = Math.PI * 0.62 + Math.PI / 2;
    r.h = 4.9;
    r.anim = (m, t) => {
      const flutua = Math.sin(t * 1.6 + m.seed) * 0.07;
      g.position.y = flutua; g.rotation.z = m.moving ? Math.sin(t * 4.4 + m.seed) * 0.03 : Math.sin(t * 0.9) * 0.012;
      if (r.bracos) { r.bracos[0].rotation.x = m.moving ? Math.sin(t * 4.4 + m.seed) * 0.4 : Math.sin(t * 1.3) * 0.08;
        r.bracos[1].rotation.x = -(m.swing || 0) * 2.1 + (m.moving ? -Math.sin(t * 4.4 + m.seed) * 0.4 : Math.sin(t * 1.3 + 1) * 0.08); }
      if (r.coroa) { const p = 1 + Math.sin(t * 3.2) * 0.05; r.coroa.scale.setScalar(p); }
      if (r.gema) r.gema.rotation.y = t * 2.4;
      if (r.peito) r.peito.rotation.y = t * 1.8;
      capa.rotation.y = Math.sin(t * 1.1) * 0.05;
    };
    return r;
  }
  function modeloCristal(r) {
    const g = new THREE.Group(); r.g.add(g);
    const pedra = PM('pedra_necropole.jpg', [1, 1], new THREE.Color(0.4, 0.38, 0.48));
    const base = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 1.15, 0.7, 9), pedra); base.position.y = 0.35; base.castShadow = base.receiveShadow = true; g.add(base);
    const cm = new THREE.MeshPhongMaterial({ color: 0x6a3aff, emissive: 0x3a14a8, specular: 0xd8c8ff, shininess: 90, flatShading: true, transparent: true, opacity: 0.94 });
    r.mats.push(pedra, cm);
    const pedras = [];
    [[0, 1.75, 0, 0.5, 1.9, 0], [-0.55, 1.15, 0.25, 0.3, 1.1, 0.4], [0.55, 1.3, -0.2, 0.34, 1.3, -0.35], [0.15, 1.0, 0.55, 0.24, 0.85, 0.25]].forEach(([x, y, z, raio, alt, incl]) => {
      const c = new THREE.Mesh(new THREE.ConeGeometry(raio, alt, 6), cm); c.position.set(x, y, z); c.rotation.z = incl; c.castShadow = true; g.add(c); pedras.push(c); });
    const nucleo = new THREE.Mesh(new THREE.OctahedronGeometry(0.3), new THREE.MeshBasicMaterial({ color: 0xd8b8ff, toneMapped: false }));
    nucleo.position.y = 1.9; g.add(nucleo);
    r.h = 3.1;
    r.anim = (m, t) => { nucleo.rotation.y = t * 2; nucleo.position.y = 1.9 + Math.sin(t * 2.2 + m.seed) * 0.12; cm.emissiveIntensity = 0.85 + Math.sin(t * 3 + m.seed) * 0.3; };
    return r;
  }

  // ---------------- registro dos monstros (lv 999 no molde: ninguém os escolhe por nível)
  const TIPOS = {};
  for (const F of FAIXAS) {
    for (const [t, nome, base] of F.tipos) TIPOS[t] = { name: nome, base, faixa: F };
    if (F.mini) TIPOS[F.mini[0]] = { name: F.mini[1], base: F.mini[2], faixa: F, mini: true };
  }
  TIPOS.qm_thornox = { name: 'Thornox Coroado', faixa: FAIXAS[5], mini: true, chefe: true };
  TIPOS.qm_cristal_coroa = { name: 'Cristal da Coroa', faixa: FAIXAS[5], objeto: true };
  for (const [t, o] of Object.entries(TIPOS)) {
    MOBDEF[t] = { name: o.name, ...(o.base ? { base: o.base } : {}), lv: 999, hp: 1000, atk: 10, def: 0,
      speed: o.objeto ? 0 : o.chefe ? 3.1 : o.mini ? 2.7 : 2.9, aggro: o.objeto ? 0 : 34, xp: 0, zeny: [1, 1], respawn: 1e9, drops: [],
      ...(o.mini ? { mini: true } : {}), ...(o.objeto ? { objeto: true } : {}) };
    if (typeof SPR_MOBS !== 'undefined') {
      if (t === 'qm_thornox') SPR_MOBS[t] = { img: 'e_semRosto', h: 5.2 };
      else if (t === 'qm_cristal_coroa') SPR_MOBS[t] = { img: 'e_fragmento', h: 3.0, float: true };
      else if (o.base && SPR_MOBS[o.base]) SPR_MOBS[t] = { ...SPR_MOBS[o.base], h: (SPR_MOBS[o.base].h || 2) * (o.mini ? 1.45 : 1.08) };
    }
  }
  MOBDEF.qm_thornox.modelo = modeloThornox;
  MOBDEF.qm_cristal_coroa.modelo = modeloCristal;

  // ---------------- desenhos gravados (canvas): símbolos, quinta marca, inscrição
  function desenhaSimbolo(x, sim, cx, cy, s, cor, alfa = 1) {
    x.save(); x.translate(cx, cy); x.globalAlpha = alfa; x.strokeStyle = cor; x.fillStyle = cor;
    x.lineWidth = s * 0.07; x.lineCap = 'round'; x.shadowColor = cor; x.shadowBlur = s * 0.16;
    const circulo = (r, w) => { x.beginPath(); x.arc(0, 0, r, 0, TAU); if (w) { const lw = x.lineWidth; x.lineWidth = w; x.stroke(); x.lineWidth = lw; } else x.stroke(); };
    if (sim === 'luz') { circulo(s * 0.3); x.beginPath(); x.arc(0, 0, s * 0.13, 0, TAU); x.fill();
      for (let k = 0; k < 8; k++) { const a = k / 8 * TAU, r1 = s * 0.42, r2 = s * (k % 2 ? 0.58 : 0.72);
        x.beginPath(); x.moveTo(Math.cos(a) * r1, Math.sin(a) * r1); x.lineTo(Math.cos(a) * r2, Math.sin(a) * r2); x.stroke(); } }
    else if (sim === 'sombra') { x.beginPath(); x.arc(0, 0, s * 0.52, Math.PI * 0.32, Math.PI * 1.68); x.stroke();
      x.beginPath(); x.arc(s * 0.3, 0, s * 0.42, Math.PI * 0.42, Math.PI * 1.58); x.stroke();
      x.beginPath(); x.arc(s * 0.34, -s * 0.34, s * 0.07, 0, TAU); x.fill(); }
    else if (sim === 'memoria') { x.beginPath(); for (let t = 0; t <= 1.001; t += 0.02) { const a = t * Math.PI * 5.2, r = s * 0.68 * t;
        const px = Math.cos(a) * r, py = Math.sin(a) * r; t === 0 ? x.moveTo(px, py) : x.lineTo(px, py); } x.stroke();
      x.beginPath(); x.arc(0, 0, s * 0.08, 0, TAU); x.fill(); }
    else if (sim === 'vazio') { circulo(s * 0.55, s * 0.13);
      for (let k = 0; k < 5; k++) { const a = k / 5 * TAU - Math.PI / 2;
        x.beginPath(); x.moveTo(Math.cos(a) * s * 0.55, Math.sin(a) * s * 0.55); x.lineTo(Math.cos(a) * s * 0.78, Math.sin(a) * s * 0.78); x.stroke(); } }
    else { /* escolha: o caminho que se divide em dois, com a marca no meio */
      x.beginPath(); x.moveTo(0, s * 0.72); x.quadraticCurveTo(0, s * 0.1, -s * 0.48, -s * 0.55); x.stroke();
      x.beginPath(); x.moveTo(0, s * 0.72); x.quadraticCurveTo(0, s * 0.1, s * 0.48, -s * 0.55); x.stroke();
      x.beginPath(); x.arc(-s * 0.5, -s * 0.62, s * 0.1, 0, TAU); x.fill();
      x.beginPath(); x.arc(s * 0.5, -s * 0.62, s * 0.1, 0, TAU); x.fill();
      x.beginPath(); x.arc(0, s * 0.05, s * 0.12, 0, TAU); x.fill(); }
    x.restore();
  }
  function texturaSimbolo(sim, corCss) {
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
    /* fundo de pedra negra gravada: o símbolo nasce da pedra, não é adesivo */
    const g = x.createRadialGradient(128, 118, 10, 128, 128, 150);
    g.addColorStop(0, '#241f30'); g.addColorStop(0.75, '#16121f'); g.addColorStop(1, '#0c0913');
    x.fillStyle = g; x.fillRect(0, 0, 256, 256);
    x.strokeStyle = 'rgba(216,184,120,.55)'; x.lineWidth = 5; x.strokeRect(14, 14, 228, 228);
    x.strokeStyle = 'rgba(216,184,120,.22)'; x.lineWidth = 2; x.strokeRect(26, 26, 204, 204);
    desenhaSimbolo(x, sim, 128, 128, 92, 'rgba(0,0,0,.85)');            /* sulco escuro por baixo */
    desenhaSimbolo(x, sim, 128, 125, 92, corCss);                        /* luz dentro do sulco */
    const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; return t;
  }
  /* a quinta marca: anel, pentágono e a fenda vertical (a escolha no centro) */
  function desenhaMarca(x, cx, cy, s, cor) {
    x.save(); x.translate(cx, cy); x.strokeStyle = cor; x.fillStyle = cor; x.lineCap = 'round';
    x.shadowColor = cor; x.shadowBlur = s * 0.22;
    x.lineWidth = s * 0.075; x.beginPath(); x.arc(0, 0, s * 0.82, 0, TAU); x.stroke();
    x.lineWidth = s * 0.05; x.beginPath(); x.arc(0, 0, s * 0.68, 0, TAU); x.stroke();
    x.beginPath(); for (let k = 0; k <= 5; k++) { const a = -Math.PI / 2 + k / 5 * TAU;
      const px = Math.cos(a) * s * 0.55, py = Math.sin(a) * s * 0.55; k === 0 ? x.moveTo(px, py) : x.lineTo(px, py); } x.stroke();
    for (let k = 0; k < 5; k++) { const a = -Math.PI / 2 + k / 5 * TAU;
      x.beginPath(); x.arc(Math.cos(a) * s * 0.55, Math.sin(a) * s * 0.55, s * 0.075, 0, TAU); x.fill();
      x.beginPath(); x.moveTo(Math.cos(a) * s * 0.82, Math.sin(a) * s * 0.82); x.lineTo(Math.cos(a) * s * 0.98, Math.sin(a) * s * 0.98); x.stroke(); }
    x.lineWidth = s * 0.09; x.beginPath(); x.moveTo(0, -s * 0.42); x.lineTo(0, s * 0.42); x.stroke();   /* a fenda */
    x.beginPath(); x.arc(0, 0, s * 0.11, 0, TAU); x.fill();
    x.restore();
  }
  function texturaMarca() {
    const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
    desenhaMarca(x, 256, 259, 205, 'rgba(20,8,40,.9)');
    desenhaMarca(x, 256, 256, 205, '#ffd98a');
    desenhaMarca(x, 256, 256, 150, 'rgba(176,112,255,.55)');
    const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; return t;
  }
  function texturaInscricao() {
    const c = document.createElement('canvas'); c.width = 2048; c.height = 256; const x = c.getContext('2d');
    const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, '#1d1828'); g.addColorStop(0.5, '#100c18'); g.addColorStop(1, '#08060e');
    x.fillStyle = g; x.fillRect(0, 0, 2048, 256);
    x.strokeStyle = 'rgba(216,184,120,.8)'; x.lineWidth = 6; x.strokeRect(18, 18, 2012, 220);
    x.strokeStyle = 'rgba(216,184,120,.3)'; x.lineWidth = 2; x.strokeRect(36, 36, 1976, 184);
    x.textAlign = 'center'; x.textBaseline = 'middle';
    x.font = '900 92px Cinzel, Georgia, serif'; x.shadowColor = '#f2c86a'; x.shadowBlur = 18;
    x.fillStyle = '#e8d5a0'; x.fillText('AQUI REPOUSA AQUILO QUE NÃO DEVERIA TER SIDO CRIADO', 1024, 132, 1920);
    const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; return t;
  }
  /* medalhão do chão: anéis de símbolos gravados em volta do centro da sala circular */
  function texturaMedalhao() {
    const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d');
    x.clearRect(0, 0, 1024, 1024);
    const cores = ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff', '#f2c86a'];
    for (const [r, w, cor] of [[486, 7, 'rgba(216,184,120,.9)'], [452, 3, 'rgba(216,184,120,.5)'], [330, 5, 'rgba(176,112,255,.75)'], [300, 2, 'rgba(216,184,120,.45)'], [150, 4, 'rgba(216,184,120,.8)']]) {
      x.strokeStyle = cor; x.lineWidth = w; x.shadowColor = cor; x.shadowBlur = 10;
      x.beginPath(); x.arc(512, 512, r, 0, TAU); x.stroke(); }
    SIMBOLOS.forEach((sim, i) => { const a = -Math.PI / 2 + i / 5 * TAU;
      desenhaSimbolo(x, sim, 512 + Math.cos(a) * 390, 512 + Math.sin(a) * 390, 62, cores[i], 0.95); });
    for (let k = 0; k < 40; k++) { const a = k / 40 * TAU;   /* runas menores entre os anéis */
      x.save(); x.translate(512 + Math.cos(a) * 315, 512 + Math.sin(a) * 315); x.rotate(a + Math.PI / 2);
      x.strokeStyle = 'rgba(232,213,160,.65)'; x.lineWidth = 4; x.shadowBlur = 0;
      x.beginPath(); x.moveTo(0, -13); x.lineTo(0, 13); x.moveTo(0, -6); x.lineTo(k % 2 ? 9 : -9, 4); x.stroke(); x.restore(); }
    desenhaMarca(x, 512, 512, 128, '#ffd98a');
    const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; return t;
  }
  const brilhoTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
    const g = x.createRadialGradient(64, 64, 2, 64, 64, 64);
    g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.3, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    x.fillStyle = g; x.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })();
  const chamaTex = (() => { const c = document.createElement('canvas'); c.width = 96; c.height = 160; const x = c.getContext('2d');
    const g = x.createRadialGradient(48, 118, 4, 48, 96, 78);
    g.addColorStop(0, 'rgba(255,252,230,1)'); g.addColorStop(0.35, 'rgba(255,214,130,.9)');
    g.addColorStop(0.7, 'rgba(255,140,50,.45)'); g.addColorStop(1, 'rgba(255,90,20,0)');
    x.fillStyle = g; x.beginPath(); x.moveTo(48, 2); x.quadraticCurveTo(88, 84, 76, 128);
    x.quadraticCurveTo(64, 156, 48, 156); x.quadraticCurveTo(32, 156, 20, 128); x.quadraticCurveTo(8, 84, 48, 2); x.fill();
    return new THREE.CanvasTexture(c); })();

  // ---------------- a sala (construída uma vez; visible=false fora dela)
  const M = { i: C.zona, mina: true, zona: C.zona, x: C.x, z: TZ, y: 0, r: C.r };
  ZONAS_EXTRA.push(M);
  if (typeof ZONES !== 'undefined') ZONES[C.zona] = { name: C.nome, music: C.musica };
  const SAIDA = { x: LIM.x + C.portal.x - 18, z: LIM.z + C.portal.z };   /* em frente ao portal (18 m) */
  const ENTRADA = { x: M.x, z: M.z + C.r - 10 };
  const g = new THREE.Group(); g.position.set(M.x, 0, M.z); g.visible = false; scene.add(g);
  const R = C.r;
  const pedraNegra = (rep, tom) => PM('pedra_necropole.jpg', rep, tom, { emissive: new THREE.Color(tom).multiplyScalar(0.16), emissiveMap: photo('pedra_necropole.jpg', rep) });
  const pedraTemplo = (rep, tom) => PM('pedra_templo.jpg', rep, tom, { emissive: new THREE.Color(tom).multiplyScalar(0.14), emissiveMap: photo('pedra_templo.jpg', rep) });
  const ouroM = new THREE.MeshPhongMaterial({ color: 0xb08a40, specular: 0xffe0a0, shininess: 75, emissive: 0x241806 });
  const obsidiana = new THREE.MeshPhongMaterial({ color: 0x16121f, specular: 0x7a68b8, shininess: 65 });
  const add = (geo, mat, x, y, z, ry = 0) => { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.rotation.y = ry; o.castShadow = true; o.receiveShadow = true; g.add(o); return o; };
  const semSombra = o => { o.castShadow = false; return o; };

  /* chão de pedra negra antiga + medalhão de símbolos + anéis que acendem */
  semSombra(add(new THREE.CircleGeometry(R + 1, 64).rotateX(-Math.PI / 2), pedraNegra([15, 15], new THREE.Color(0.42, 0.4, 0.52)), 0, 0, 0));
  const medalhao = semSombra(add(new THREE.CircleGeometry(19, 56).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaMedalhao(), transparent: true, opacity: 0.92, depthWrite: false, toneMapped: false }), 0, 0.04, -2));
  medalhao.receiveShadow = false;
  const aneis = [8.5, 14.5, 21].map((r, i) => semSombra(add(new THREE.RingGeometry(r - 0.16, r + 0.16, 72).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: i === 1 ? 0xb070ff : 0xf2c86a, transparent: true, opacity: 0.4, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }), 0, 0.05 + i * 0.004, -2)));
  /* caminho de lajes da entrada até o centro, com variação de tom */
  for (let k = 0; k < 9; k++) { const tom = 0.5 + (k % 3) * 0.09;
    semSombra(add(new THREE.BoxGeometry(4.6 - (k % 2) * 0.5, 0.09, 3.4), pedraTemplo([1, 1], new THREE.Color(tom, tom * 0.96, tom * 1.08)), (k % 2 ? 0.35 : -0.35), 0.045, 31 - k * 3.6)); }

  /* parede circular e cúpula: a sala do livro é redonda e antiga */
  semSombra(add(new THREE.CylinderGeometry(R + 0.6, R + 1.6, 17, 56, 1, true), pedraNegra([26, 3], new THREE.Color(0.36, 0.34, 0.46)), 0, 8.5, 0)).material.side = THREE.BackSide;
  const cupula = semSombra(add(new THREE.SphereGeometry(R + 2, 40, 18, 0, TAU, 0, Math.PI * 0.42),
    new THREE.MeshLambertMaterial({ map: photo('pedra_necropole.jpg', [18, 5]), color: new THREE.Color(0.24, 0.22, 0.34), side: THREE.BackSide, emissive: new THREE.Color(0.05, 0.045, 0.09) }), 0, 9.5, 0));
  /* friso dourado correndo a parede e rodapé de pedra mais clara */
  semSombra(add(new THREE.TorusGeometry(R + 0.35, 0.14, 6, 72).rotateX(Math.PI / 2), ouroM, 0, 11.6, 0));
  semSombra(add(new THREE.CylinderGeometry(R + 0.45, R + 0.45, 1.1, 56, 1, true), pedraTemplo([26, 0.5], new THREE.Color(0.5, 0.47, 0.56)), 0, 0.55, 0)).material.side = THREE.BackSide;

  /* colunas em volta (com sombra de contato falsa) e arcos entre elas */
  const sombraGeo = new THREE.CircleGeometry(1, 24).rotateX(-Math.PI / 2);
  const sombraMat = new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.42, depthWrite: false });
  const sombras = new THREE.InstancedMesh(sombraGeo, sombraMat, 24); let nSombras = 0;
  const m4 = new THREE.Matrix4();
  const contato = (x, z, r) => { if (nSombras >= 24) return; m4.makeScale(r, 1, r); m4.setPosition(x, 0.06, z); sombras.setMatrixAt(nSombras++, m4); };
  const colM = pedraTemplo([2, 5], new THREE.Color(0.52, 0.5, 0.62)), colBaseM = pedraNegra([1, 1], new THREE.Color(0.44, 0.42, 0.54));
  const NCOL = 10;
  for (let k = 0; k < NCOL; k++) {
    const a = k / NCOL * TAU + Math.PI / NCOL, x = Math.sin(a) * (R - 4.2), z = Math.cos(a) * (R - 4.2);
    if (z > R - 9 && Math.abs(x) < 7) continue;                       /* o lado da entrada fica livre */
    add(new THREE.CylinderGeometry(1.35, 1.6, 0.9, 14), colBaseM, x, 0.45, z);
    add(new THREE.CylinderGeometry(0.92, 1.08, 10.6, 16), colM, x, 6.2, z);
    add(new THREE.TorusGeometry(1.02, 0.1, 6, 22).rotateX(Math.PI / 2), ouroM, x, 9.4, z);
    add(new THREE.CylinderGeometry(1.45, 1.1, 0.85, 14), colBaseM, x, 11.9, z);
    contato(x, z, 2.3);
    if (typeof addOb === 'function') addOb(M.x + x, M.z + z, 1.5);
    const a2 = (k + 1) / NCOL * TAU + Math.PI / NCOL, mx = Math.sin((a + a2) / 2) * (R - 4.2), mz = Math.cos((a + a2) / 2) * (R - 4.2);
    if (!(mz > R - 9 && Math.abs(mx) < 9)) {                          /* arco ligando as colunas */
      const arco = add(new THREE.TorusGeometry(11.4, 0.42, 8, 26, Math.PI * 0.62), colBaseM, mx, 5.4, mz);
      arco.rotation.y = (a + a2) / 2 + Math.PI / 2; arco.rotation.z = Math.PI * 0.19;
    }
  }
  sombras.count = nSombras; g.add(sombras);

  /* estandartes de luz e escuridão entre as colunas (arte que já existe no jogo) */
  const estandarte = (arq, a) => {
    const t = new THREE.TextureLoader().load((window.GAME_BASE || '') + 'arte/' + arq);
    t.encoding = THREE.sRGBEncoding; t.anisotropy = 8;
    const x = Math.sin(a) * (R - 1.6), z = Math.cos(a) * (R - 1.6);
    const p = semSombra(add(new THREE.PlaneGeometry(3.1, 6.4, 6, 1),
      new THREE.MeshLambertMaterial({ map: t, transparent: true, alphaTest: 0.45, side: THREE.DoubleSide, emissive: 0x2a2438 }), x, 7.4, z));
    p.rotation.y = a + Math.PI; p.receiveShadow = false;
    const pos = p.geometry.attributes.position;                       /* ondulação fixa do tecido */
    for (let i = 0; i < pos.count; i++) pos.setZ(i, Math.sin((pos.getX(i) / 3.1 + 0.5) * Math.PI * 2) * 0.16 * (1 - (pos.getY(i) / 6.4 + 0.5)));
    pos.needsUpdate = true; p.geometry.computeVertexNormals();
    add(new THREE.CylinderGeometry(0.07, 0.07, 3.9, 8).rotateZ(Math.PI / 2), ouroM, x, 10.75, z, a + Math.PI / 2);
    return p;
  };
  const estandartes = [estandarte('estandarte_luz.webp', Math.PI * 0.72), estandarte('estandarte_escuridao.webp', Math.PI * 1.28),
    estandarte('estandarte_escuridao.webp', Math.PI * 0.28), estandarte('estandarte_luz.webp', Math.PI * 1.72)];

  /* ---------------- a porta enorme de pedra negra (norte), com a quinta marca */
  const porta = new THREE.Group(); porta.position.set(0, 0, -R + 2.2); g.add(porta);
  const pAdd = (geo, mat, x, y, z) => { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.castShadow = true; o.receiveShadow = true; porta.add(o); return o; };
  const folhaM = pedraNegra([2, 4], new THREE.Color(0.3, 0.29, 0.4));
  for (const s of [-1, 1]) {
    const folha = pAdd(new THREE.BoxGeometry(4.6, 13.5, 0.9), folhaM, s * 2.35, 6.75, 0);
    /* painéis rebaixados com moldura dourada em cada folha */
    for (const py of [3.1, 6.9, 10.7]) {
      pAdd(new THREE.BoxGeometry(3.5, 3.0, 0.14), obsidiana, s * 2.35, py, 0.5);
      const mold = pAdd(new THREE.BoxGeometry(3.72, 3.22, 0.08), ouroM, s * 2.35, py, 0.44); mold.castShadow = false;
      const dentro = pAdd(new THREE.BoxGeometry(3.5, 3.0, 0.1), folhaM, s * 2.35, py, 0.47); dentro.castShadow = false;
    }
    /* argola de ouro da folha */
    const arg = pAdd(new THREE.TorusGeometry(0.55, 0.09, 8, 26), ouroM, s * 0.85, 5.6, 0.72);
    pAdd(new THREE.SphereGeometry(0.2, 12, 10), ouroM, s * 0.85, 6.25, 0.55);
    /* pilastra da porta com capitel */
    pAdd(new THREE.BoxGeometry(1.9, 1.2, 1.9), colBaseM, s * 5.9, 0.6, 0.3);
    pAdd(new THREE.CylinderGeometry(0.85, 1.0, 12.4, 16), colM, s * 5.9, 7.4, 0.3);
    pAdd(new THREE.TorusGeometry(0.95, 0.1, 6, 22).rotateX(Math.PI / 2), ouroM, s * 5.9, 12.6, 0.3);
    pAdd(new THREE.BoxGeometry(2.1, 1.0, 2.1), colBaseM, s * 5.9, 14.1, 0.3);
    if (typeof addOb === 'function') addOb(M.x + s * 5.9, M.z - R + 2.5, 1.4);
  }
  pAdd(new THREE.BoxGeometry(0.35, 13.5, 0.25), ouroM, 0, 6.75, 0.55);                 /* fresta central dourada */
  pAdd(new THREE.BoxGeometry(14.6, 2.5, 1.7), colBaseM, 0, 15.2, 0.2);                 /* verga */
  const inscricao = pAdd(new THREE.PlaneGeometry(13.8, 1.72),
    new THREE.MeshBasicMaterial({ map: texturaInscricao(), toneMapped: false }), 0, 15.2, 1.08);
  inscricao.castShadow = false;
  /* a quinta marca brilhante no centro da porta, com halo */
  const marcaMat = new THREE.MeshBasicMaterial({ map: texturaMarca(), transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
  const marca = pAdd(new THREE.PlaneGeometry(6.4, 6.4), marcaMat, 0, 8.6, 0.78); marca.castShadow = false;
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xf2c86a, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  halo.scale.set(11, 11, 1); halo.position.set(0, 8.6, 1.1); porta.add(halo);
  /* degraus largos diante da porta */
  for (let k = 0; k < 4; k++) semSombra(add(new THREE.BoxGeometry(15 - k * 1.6, 0.32, 1.5),
    pedraTemplo([4, 0.6], new THREE.Color(0.46 + k * 0.05, 0.44 + k * 0.05, 0.54 + k * 0.05)), 0, 0.16 + k * 0.32, -R + 7.6 - k * 1.35));
  if (typeof addOb === 'function') { addOb(M.x - 3, M.z - R + 2.2, 3.4); addOb(M.x + 3, M.z - R + 2.2, 3.4); }

  /* ☀️ o sol negro ao fundo (livro II, cap. 2): disco negro com coroa violeta, sobre a porta */
  const solNegro = new THREE.Group(); solNegro.position.set(0, 21.5, -R + 6); g.add(solNegro);
  const disco = new THREE.Mesh(new THREE.CircleGeometry(4.6, 48), new THREE.MeshBasicMaterial({ color: 0x030208, toneMapped: false }));
  solNegro.add(disco);
  const coroaSol = new THREE.Mesh(new THREE.RingGeometry(4.6, 5.5, 64),
    new THREE.MeshBasicMaterial({ color: 0x8a5aff, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  solNegro.add(coroaSol);
  const haloSol = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0x6a3aff, transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  haloSol.scale.set(24, 24, 1); haloSol.position.z = -0.5; solNegro.add(haloSol);
  const raios = new THREE.Group(); solNegro.add(raios);
  for (let k = 0; k < 12; k++) { const a = k / 12 * TAU;
    const raio = new THREE.Mesh(new THREE.ConeGeometry(0.32, 2.6 + (k % 3) * 0.9, 5),
      new THREE.MeshBasicMaterial({ color: 0x4a2a9a, transparent: true, opacity: 0.8, toneMapped: false }));
    raio.position.set(Math.cos(a) * 6.4, Math.sin(a) * 6.4, -0.2); raio.rotation.z = a - Math.PI / 2; raios.add(raio); }

  /* ---------------- as cinco estelas dos símbolos, que acendem por faixa */
  const estelas = SIMBOLOS.map((sim, i) => {
    const a = Math.PI + (i - 2) * 0.62;                       /* arco em volta da porta, viradas ao centro */
    const x = Math.sin(a) * (R - 8.5), z = Math.cos(a) * (R - 8.5);
    const grp = new THREE.Group(); grp.position.set(x, 0, z); grp.rotation.y = a + Math.PI; g.add(grp);
    const base = new THREE.Mesh(new THREE.CylinderGeometry(1.5, 1.9, 0.8, 10), colBaseM); base.position.y = 0.4; base.castShadow = base.receiveShadow = true; grp.add(base);
    const corpo = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.35, 4.6, 4), pedraNegra([1, 2], new THREE.Color(0.4, 0.38, 0.5)));
    corpo.position.y = 3.1; corpo.rotation.y = Math.PI / 4; corpo.castShadow = corpo.receiveShadow = true; grp.add(corpo);
    const topo = new THREE.Mesh(new THREE.ConeGeometry(1.35, 1.1, 4), obsidiana); topo.position.y = 5.95; topo.rotation.y = Math.PI / 4; topo.castShadow = true; grp.add(topo);
    const corCss = ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff', '#f2c86a'][i];
    const placaMat = new THREE.MeshBasicMaterial({ map: texturaSimbolo(sim, corCss), toneMapped: false });
    const placa = new THREE.Mesh(new THREE.PlaneGeometry(1.7, 1.7), placaMat); placa.position.set(0, 3.6, 1.02); grp.add(placa);
    const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: new THREE.Color(corCss), transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    brilho.scale.set(4.6, 4.6, 1); brilho.position.set(0, 3.6, 1.3); grp.add(brilho);
    contato(x, z, 2.2);
    if (typeof addOb === 'function') addOb(M.x + x, M.z + z, 1.6);
    return { sim, placaMat, brilho, aceso: 0 };
  });
  sombras.count = nSombras;

  /* ---------------- braseiros: tochas que apagam (na faixa Vazio, uma a uma) */
  const braseiros = [];
  for (let k = 0; k < 8; k++) {
    const a = k / 8 * TAU + Math.PI / 8, x = Math.sin(a) * (R - 12), z = Math.cos(a) * (R - 12);
    if (z > R - 16 && Math.abs(x) < 6) continue;
    const grp = new THREE.Group(); grp.position.set(x, 0, z); g.add(grp);
    const pe = new THREE.Mesh(new THREE.LatheGeometry([[0.75, 0], [0.4, 0.25], [0.3, 1.5], [0.42, 1.9], [0.95, 2.25], [1.05, 2.5], [0.8, 2.62]].map(([px, py]) => new THREE.Vector2(px, py)), 16), colBaseM);
    pe.castShadow = pe.receiveShadow = true; grp.add(pe);
    const brasa = new THREE.Mesh(new THREE.CircleGeometry(0.78, 18).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: 0xff8a3a, toneMapped: false })); brasa.position.y = 2.58; grp.add(brasa);
    const chama = new THREE.Sprite(new THREE.SpriteMaterial({ map: chamaTex, color: 0xffc878, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    chama.scale.set(1.7, 2.8, 1); chama.position.y = 3.9; grp.add(chama);
    const luzChao = new THREE.Mesh(new THREE.CircleGeometry(4.6, 26).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ map: brilhoTex, color: 0xffa050, transparent: true, opacity: 0.34, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    luzChao.position.y = 0.07; grp.add(luzChao);
    if (typeof addOb === 'function') addOb(M.x + x, M.z + z, 1.1);
    braseiros.push({ chama, brasa, luzChao, k, nivel: 1 });
  }

  /* ---------------- Erya: presença luminosa distante, nunca combatente */
  const erya = new THREE.Group(); erya.position.set(3.4, 0, -R + 10.5); g.add(erya);
  const eryaNucleo = new THREE.Mesh(new THREE.SphereGeometry(0.34, 18, 14),
    new THREE.MeshBasicMaterial({ color: 0xfff3d0, toneMapped: false })); eryaNucleo.position.y = 1.35; erya.add(eryaNucleo);
  const eryaHalo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xffe9a0, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  eryaHalo.scale.set(3.6, 4.6, 1); eryaHalo.position.y = 1.5; erya.add(eryaHalo);
  const eryaChao = new THREE.Mesh(new THREE.CircleGeometry(2.6, 26).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: brilhoTex, color: 0xffe9a0, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  eryaChao.position.y = 0.08; erya.add(eryaChao);

  /* ---------------- arco de saída (sul, atrás de quem entra) */
  const saidaZ = R - 2.2;
  for (const s of [-1, 1]) add(new THREE.BoxGeometry(0.65, 4.6, 0.65), colM, s * 2.0, 2.3, saidaZ);
  add(new THREE.BoxGeometry(4.9, 0.7, 0.8), colBaseM, 0, 4.85, saidaZ);
  const luzSaida = semSombra(add(new THREE.PlaneGeometry(3.5, 4.4),
    new THREE.MeshBasicMaterial({ color: 0xffe9c8, transparent: true, opacity: 0.55, toneMapped: false, side: THREE.DoubleSide, depthWrite: false }), 0, 2.2, saidaZ - 0.15));
  luzSaida.receiveShadow = false;
  const marcaSaida = semSombra(add(new THREE.PlaneGeometry(1.7, 1.7), marcaMat.clone(), 0, 4.85, saidaZ - 0.45));
  marcaSaida.rotation.y = Math.PI; marcaSaida.receiveShadow = false;
  const SAIDA_IN = { x: M.x, z: M.z + saidaZ - 0.6 };

  /* ---------------- luzes (poucas de verdade: 1 hemisfério + 3 pontos) */
  const hemi = new THREE.HemisphereLight(0xcfc0a8, 0x2a2018, 0.95); g.add(hemi);
  const luzCentro = new THREE.PointLight(0xffc878, 1.5, 95, 1.25); luzCentro.position.set(0, 13, -4); g.add(luzCentro);
  const luzPorta = new THREE.PointLight(0xb070ff, 1.35, 55, 1.4); luzPorta.position.set(0, 9, -R + 9); g.add(luzPorta);
  const luzErya = new THREE.PointLight(0xffe9a0, 0.9, 20, 1.6); luzErya.position.set(3.4, 2.2, -R + 10.5); g.add(luzErya);

  /* poeira/luz flutuando na sala (um Points só) */
  const NPOEIRA = (typeof TOUCH !== 'undefined' && TOUCH) ? 240 : 420;
  const poeiraPos = new Float32Array(NPOEIRA * 3);
  for (let i = 0; i < NPOEIRA; i++) { const a = Math.random() * TAU, r = Math.sqrt(Math.random()) * (R - 4);
    poeiraPos[i * 3] = Math.sin(a) * r; poeiraPos[i * 3 + 1] = 0.4 + Math.random() * 13; poeiraPos[i * 3 + 2] = Math.cos(a) * r; }
  const poeiraGeo = new THREE.BufferGeometry(); poeiraGeo.setAttribute('position', new THREE.BufferAttribute(poeiraPos, 3));
  const poeira = new THREE.Points(poeiraGeo, new THREE.PointsMaterial({ map: brilhoTex, color: 0xffe2b0, size: 0.22, transparent: true, opacity: 0.55, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
  g.add(poeira);

  /* aviso no chão do golpe antecipado do Thornox (círculo que enche) */
  const avisoGrp = new THREE.Group(); avisoGrp.visible = false; scene.add(avisoGrp);
  const avisoFundo = new THREE.Mesh(new THREE.CircleGeometry(5, 40).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: 0xb070ff, transparent: true, opacity: 0.2, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  const avisoCheio = new THREE.Mesh(new THREE.CircleGeometry(5, 40).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: 0xd8a8ff, transparent: true, opacity: 0.45, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  avisoFundo.position.y = 0.09; avisoCheio.position.y = 0.11; avisoGrp.add(avisoFundo); avisoGrp.add(avisoCheio);

  // ---------------- a corrida
  const hudCss = document.createElement('style');
  hudCss.textContent = `.qm-hud{position:fixed;left:50%;top:104px;transform:translateX(-50%);z-index:60;background:rgba(16,12,24,.85);border:2px solid #f2c86a;border-radius:12px;padding:6px 14px;color:#fff3d0;font:bold 15px Georgia,serif;text-align:center;pointer-events:none;white-space:nowrap;max-width:94vw;overflow:hidden;text-overflow:ellipsis}
  .qm-hud.hidden{display:none}.qm-hud b.pouco{color:#ff7070}.qm-hud small{opacity:.8;font-weight:normal}`;
  document.head.appendChild(hudCss);
  const hud = document.createElement('div'); hud.className = 'qm-hud hidden'; document.body.appendChild(hud);
  let run = null, leaveT = 0, armada = false, temaAtual = -1;
  const dentro = () => Math.abs(P.z - M.z) < R + 4 && Math.abs(P.x - M.x) < R + 4;
  const meus = () => mobs.filter(m => m.qm);
  const vivos = () => meus().filter(m => !m.dead && !m.d.objeto);
  const cristaisVivos = () => meus().filter(m => !m.dead && m.qmPapel === 'cristal');
  const chefeVivo = () => vivos().find(m => m.qmPapel === 'chefe');

  function aplicarTema(idx) {
    temaAtual = idx; const F = FAIXAS[idx];
    hemi.color.setHex(F.hemi[0]); hemi.groundColor.setHex(F.hemi[1]); hemi.intensity = F.hemi[2];
    luzCentro.color.setHex(F.luz); luzCentro.intensity = idx === 4 ? 0.85 : 1.5;
    luzPorta.intensity = idx >= 4 ? 1.7 : 1.25;
    aneis.forEach((a, i) => { a.material.color.setHex(i === 1 ? F.cor : 0xf2c86a); });
    poeira.material.color.setHex(F.cor);
    estelas.forEach(e => { e.aceso = (F.sim === 'tunel' || e.sim === F.sim || SIMBOLOS.indexOf(e.sim) < idx - 1) ? 1 : 0.16; });
    braseiros.forEach((b, i) => { b.alvo = F.tochas >= 1 ? 1 : F.tochas <= 0 ? 0 : (i / braseiros.length < F.tochas ? 1 : 0); });
    solNegro.visible = idx >= 4;
    erya.visible = true;
  }
  function fogDaSala() {
    if (!scene.fog || temaAtual < 0) return;
    scene.fog.color.setHex(FAIXAS[temaAtual].fog); scene.fog.near = 16; scene.fog.far = 82;
  }
  function fogNormal() {
    if (!scene.fog) return;
    const touch = typeof TOUCH !== 'undefined' && TOUCH;
    scene.fog.near = touch ? 32 : 38; scene.fog.far = touch ? 125 : 165;
  }
  function limpar() {
    for (const m of meus()) { m.dead = true; scene.remove(m.model.g); if (m.lab) m.lab.remove(); }
    mobs = mobs.filter(m => !m.qm);
    avisoGrp.visible = false;
  }
  function dar(it, n, lista) {
    if (!ITEMS[it] || n <= 0) return;
    P.inv[it] = (P.inv[it] || 0) + n;
    lista.push(`${typeof icoTxt === 'function' ? icoTxt(it) : ITEMS[it].ic} ${ITEMS[it].name}${n > 1 ? ' ×' + n : ''}`);
  }
  /* contador do baú do dia (só isto vai para o save, em P.dgSemana que já salva) */
  function registro() {
    P.dgSemana = P.dgSemana || {};
    const hoje = new Date().toISOString().slice(0, 10);
    let q = P.dgSemana.quintamarca;
    if (!q || typeof q !== 'object') q = P.dgSemana.quintamarca = { d: hoje, baus: {}, melhor: -1 };
    if (q.d !== hoje) { q.d = hoje; q.baus = {}; }
    q.baus = q.baus || {};
    return q;
  }
  function premiar() {
    if (!run || run.pago) return; run.pago = true;
    const F = FAIXAS[run.f], q = registro(), cheio = (q.baus[run.f] || 0) < BAUS_DIA;
    if (cheio) q.baus[run.f] = (q.baus[run.f] || 0) + 1;
    if (run.f > (q.melhor ?? -1)) q.melhor = run.f;
    const base = escala(run.mobLv).zeny, ganhou = [];
    const zeny = Math.round(base * (run.f === 5 ? 24 : 12) * (cheio ? 1 : 0.25));
    P.zeny += zeny;
    if (cheio) {
      dar('red_g', 2 + run.f, ganhou); dar('blue_m', 2 + run.f, ganhou);
      if (run.f >= 2) dar('fragmento_dourado', run.f >= 5 ? 3 : run.f >= 4 ? 2 : 1, ganhou);
      if (run.f >= 3 && Math.random() < 0.5) dar('essencia', 1, ganhou);
      if (run.f === 5 && Math.random() < 0.35) dar('fragmento_dourado', 2, ganhou);
    }
    log(`✴️ <b>Baú da Quinta Marca (${F.nome}):</b> <b>${num(zeny)} cr</b>${ganhou.length ? ', ' + ganhou.join(', ') : ''}.${cheio ? ` <small>Baús cheios hoje nesta faixa: ${q.baus[run.f]} de ${BAUS_DIA}.</small>` : ' <small>Os baús cheios de hoje nesta faixa acabaram: amanhã voltam.</small>'}`, 'gold');
    Audio8.sfx('level'); burst(new THREE.Vector3(P.x, P.y + 1.4, P.z), 0xf2c86a, 60, 7, 1.2);
    salvar();
  }
  function criar(tipo, x, z, papel) {
    const F = FAIXAS[run.f], L = run.mobLv, E = escala(L);
    const m = spawnMob(tipo, null, { x, z });
    const mini = papel === 'mini', chefe = papel === 'chefe', cristal = papel === 'cristal';
    const hp = cristal ? Math.round(E.hp * 2.2) : Math.round(E.hp * (chefe ? 16 : mini ? 11 : 1) * (0.9 + Math.random() * 0.2));
    const drops = cristal ? [] : [['red_g', 0.16], ['blue_m', 0.16], ['fragmento_dourado', 0.008 + run.f * 0.004]].filter(([id]) => ITEMS[id]);
    m.d = { ...m.d, lv: L + (chefe ? 5 : mini ? 3 : 0), hp, atk: Math.round(E.atk * (chefe ? 1.45 : mini ? 1.3 : 1)),
      def: Math.round(E.def * (chefe ? 1.25 : mini ? 1.15 : 1)),
      xp: Math.round((typeof xpNeed === 'function' ? xpNeed(Math.min(299, L)) : 1000) * (chefe ? 0.9 : mini ? 0.3 : 0.013)),
      zeny: cristal ? [0, 0] : [Math.round(E.zeny * (mini || chefe ? 6 : 0.7)), Math.round(E.zeny * (mini || chefe ? 9 : 1.3))],
      aggro: cristal ? 0 : 40, respawn: 1e9, drops };
    Object.defineProperty(m.d, 'semPen', { get: () => (typeof P !== 'undefined' && P.lv || 1) <= F.max + 5, enumerable: true, configurable: true });
    m.hp = m.maxHp = hp; m.noRespawn = true; m.towerFloor = C.zona; m.qm = true; m.qmPapel = papel;
    m.face = Math.atan2(P.x - x, P.z - z);
    if (mini) m.model.g.scale.multiplyScalar(1.5);
    if (chefe) m.model.g.scale.multiplyScalar(1.35);
    /* anel de luz da faixa sob o monstro (recolor sem tocar no material compartilhado) */
    const anel = new THREE.Mesh(new THREE.RingGeometry(0.85, 1.05, 32).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: F.cor, transparent: true, opacity: cristal ? 0.75 : 0.5, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
    anel.position.y = 0.07; anel.scale.setScalar(chefe ? 2.4 : mini ? 2.0 : 1.15); m.model.g.add(anel);
    const sp = m.lab && m.lab.querySelector('span');
    if (sp) sp.innerHTML = cristal ? `💠 ${m.d.name}` : `${m.d.name} <small>Nv ${m.d.lv}</small>`;
    burst(new THREE.Vector3(x, 1.2, z), F.cor, chefe ? 70 : 18, chefe ? 8 : 4, 0.9);
    return m;
  }
  function onda(i) {
    const F = FAIXAS[run.f], n = [6, 8, 9][i] || 8;
    for (let k = 0; k < n; k++) {
      const a = k / n * TAU + i * 0.8 + Math.random() * 0.4, r = 13 + (k % 3) * 5.5;
      criar(F.tipos[k % F.tipos.length][0], M.x + Math.sin(a) * r, M.z - 2 + Math.cos(a) * r * 0.88, 'onda');
    }
    run.onda = i;
    banner(`✴️ ${F.nome.toUpperCase()} · ONDA ${i + 1} DE 3`);
    log(`✴️ <b>Onda ${i + 1} de 3</b> — ${SIM_NOME[F.sim]} desperta na sala circular.`, 'bad');
    Audio8.sfx('boom');
  }
  function chamarMini() {
    const F = FAIXAS[run.f];
    criar(F.mini[0], M.x, M.z - 15, 'mini');
    run.onda = 3;
    banner(`✴️ ${F.mini[1].toUpperCase()}`);
    log(`✴️ <b>${F.mini[1]}</b> guarda a porta da faixa ${F.nome}. Derrube-o para abrir o baú.`, 'bad');
    Audio8.sfx('boom');
  }
  function chamarCristais(n) {
    for (let k = 0; k < n; k++) {
      const a = Math.PI / 4 + k / n * TAU;
      criar('qm_cristal_coroa', M.x + Math.sin(a) * 16, M.z - 2 + Math.cos(a) * 16, 'cristal');
    }
    run.cristais = (run.cristais || 0) + 1;
  }
  function chamarChefe() {
    const chefe = criar('qm_thornox', M.x, M.z - 17, 'chefe');
    run.onda = 3; run.chefe = chefe; run.escudos = 0; run.antecipaT = 7; run.golpeT = 10; run.aviso = null;
    chamarCristais(4);
    banner('👑 THORNOX COROADO');
    log('👑 <b>Thornox Coroado</b> surgiu diante da porta. <i>“Sentiu minha falta?”</i> Ele <b>antecipa cada golpe</b>: enquanto os <b>💠 Cristais da Coroa</b> estiverem de pé, ele é <b>imune</b>. Quebre os cristais — o alvo é a coroa, e vencer é libertar.', 'bad');
    log('✨ <b>Erya</b> (de longe): <i>“Não tente vencê-lo. Liberte-o.”</i>', 'sys');
    Audio8.sfx('boom');
  }
  function concluir() {
    if (!run || run.acabou) return;
    run.acabou = true;
    const F = FAIXAS[run.f];
    banner(`✴️ ${F.nome.toUpperCase()}: LIMPO!`);
    if (run.f === 5) {
      log('👑 A coroa de ossos se partiu. Sob a armadura negra havia só um homem velho e cansado. <i>“Eu tentei. Tudo. Tentei salvar vocês.”</i> — e ele se desfez em luz dourada. <b>Você não o venceu: você o libertou.</b>', 'gold');
      log('✨ <b>Erya:</b> <i>“Então é isso. Você escolheu. Foi exatamente assim que tudo começou.”</i>', 'sys');
    } else {
      log(`✴️ A faixa <b>${F.nome}</b> silenciou. O símbolo de ${SIM_NOME[F.sim]} continua aceso na parede. Saia pelo arco de luz ao sul.`, 'gold');
      log(`✨ <b>Erya</b> (de longe): <i>“${FAIXAS[Math.min(5, run.f + 1)].erya}”</i>`, 'sys');
    }
    premiar();
  }
  function entrar(idx) {
    const F = FAIXAS[idx];
    if (!F || P.dead) return;
    if (P.lv < F.min) {
      Audio8.sfx('miss');
      log(`🔒 A faixa <b>${F.nome}</b> (${F.min}–${F.max}) ainda não se abre para você: ela pede <b>nível ${F.min}</b> e você está no <b>${P.lv}</b>. A marca não recusa por crueldade — ela espera. Volte quando estiver pronto.`, 'bad');
      return;
    }
    limpar();
    aplicarTema(idx);
    if (typeof autoStop === 'function') autoStop('');
    P.x = ENTRADA.x; P.z = ENTRADA.z; P.y = 0; P.vy = 0; P.face = Math.PI;
    camS.yaw = 0; camS.x = P.x; camS.z = P.z; camS.y = 0;
    P.protT = time + 3; Audio8.sfx('warp'); leaveT = 1.5; armada = false;
    run = { f: idx, mobLv: Math.max(F.min, Math.min(F.max, P.lv)), onda: -1, espera: 3.5, fim: time + TEMPO,
      acabou: false, pago: false, chefe: null, escudos: 0, cristais: 0, aviso: null, antecipaT: 0, golpeT: 0 };
    hud.classList.remove('hidden');
    banner(`✴️ ${F.nome.toUpperCase()} · ${F.min}–${F.max}`);
    log(`✴️ <b>Catacumba da Quinta Marca — ${F.nome} (${F.min}–${F.max}).</b> Túneis sob a Cidade sem Nome. Na porta de pedra negra lê-se: <i>“Aqui repousa aquilo que não deveria ter sido criado.”</i> Três ondas e ${idx === 5 ? 'o <b>Thornox Coroado</b>' : 'o guardião da faixa'} em <b>${TEMPO / 60} minutos</b>. A saída é o arco de luz ao sul.`, 'gold');
    log(`✨ Uma presença luminosa espera perto da porta. <b>Erya:</b> <i>“${F.erya}”</i>`, 'sys');
    if (idx === 4) log('🕯️ As tochas começam a apagar, uma a uma…', 'bad');
  }
  function sair(msg) {
    limpar(); run = null; hud.classList.add('hidden'); fogNormal();
    const q = (typeof pontoLivre === 'function' && pontoLivre(SAIDA.x, SAIDA.z)) || SAIDA;
    P.x = q.x; P.z = q.z; P.y = groundY(P.x, P.z); P.vy = 0; P.face = -Math.PI / 2;
    camS.yaw = 0; camS.x = P.x; camS.z = P.z; Audio8.sfx('warp'); leaveT = 1.5;
    if (msg) log(msg, 'sys');
  }
  /* golpe antecipado: ele marca onde você está e bate ali (saia do círculo) */
  function mecanicasChefe(dt) {
    const ch = chefeVivo(); if (!ch || !run || run.acabou) { avisoGrp.visible = false; return; }
    const cristais = cristaisVivos().length;
    ch.invul = cristais > 0;
    if (run.escudos < 2 && !ch.invul && ch.hp / ch.maxHp <= (run.escudos === 0 ? 0.66 : 0.33)) {
      run.escudos++; chamarCristais(run.escudos === 1 ? 3 : 4);
      banner('👑 A COROA SE REFAZ');
      log('👑 A coroa de ossos <b>pulsou</b> e chamou novos <b>💠 Cristais da Coroa</b>. Ele voltou a ficar <b>imune</b>: quebre os cristais de novo.', 'bad');
      Audio8.sfx('warp');
    }
    /* antecipação: ele já sabe para onde você vai e surge ao seu lado */
    if ((run.antecipaT -= dt) <= 0) {
      run.antecipaT = 9 + Math.random() * 3;
      const a = Math.atan2(P.x - ch.x, P.z - ch.z) + (Math.random() < 0.5 ? 1.9 : -1.9);
      burst(new THREE.Vector3(ch.x, 2, ch.z), 0xb070ff, 34, 6, 0.8);
      ch.x = Math.max(M.x - R + 6, Math.min(M.x + R - 6, P.x + Math.sin(a) * 4.2));
      ch.z = Math.max(M.z - R + 6, Math.min(M.z + R - 6, P.z + Math.cos(a) * 4.2));
      ch.face = Math.atan2(P.x - ch.x, P.z - ch.z); ch.atkCd = Math.max(ch.atkCd || 0, 0.9);
      burst(new THREE.Vector3(ch.x, 2, ch.z), 0xf2c86a, 34, 6, 0.8);
      if (typeof floater === 'function') floater(ch.x, 5.4, ch.z, 'Ele já sabia.', 'miss');
      Audio8.sfx('warp');
    }
    /* golpe marcado no chão */
    if (run.aviso) {
      const av = run.aviso; av.t += dt;
      avisoGrp.visible = true; avisoGrp.position.set(av.x, 0, av.z);
      const p = Math.min(1, av.t / 1.6); avisoCheio.scale.setScalar(Math.max(0.02, p));
      if (av.t >= 1.6) {
        run.aviso = null; avisoGrp.visible = false;
        burst(new THREE.Vector3(av.x, 1, av.z), 0xb070ff, 46, 8, 0.9); Audio8.sfx('boom');
        if (!P.dead && Math.hypot(P.x - av.x, P.z - av.z) < 5 && !(P.dashT > 0) && !(P.protT && time < P.protT)) {
          const dmg = Math.max(1, Math.round(stats.maxHp() * 0.2));
          P.hp -= dmg; P.hurtT = 0.2; P.sit = false;
          if (typeof floater === 'function') floater(P.x, P.y + 2, P.z, dmg, 'hurt');
          Audio8.sfx('ouch'); if (typeof hurtFlash === 'function') hurtFlash(0.2); if (typeof breakCast === 'function') breakCast();
          log('👑 O golpe caiu <b>onde você estava</b>: ele antecipou o seu passo. Saia do círculo violeta!', 'bad');
          if (P.hp <= 0) { P.hp = 0; P.dead = true; P.deadT = typeof Res !== 'undefined' ? Res.espera() : 3; P.combo = 0; onDeath(); }
        }
      }
    } else if ((run.golpeT -= dt) <= 0) {
      run.golpeT = 11 + Math.random() * 4;
      run.aviso = { x: P.x, z: P.z, t: 0 };
      log('👑 O chão <b>marcou</b> onde você está. Saia do círculo!', 'bad');
    }
  }
  function animarSala(dt) {
    const t = time;
    marcaMat.opacity = 0.88 + Math.sin(t * 2.1) * 0.12;
    halo.material.opacity = 0.42 + Math.sin(t * 2.1) * 0.14;
    halo.scale.setScalar(10.6 + Math.sin(t * 2.1) * 0.9);
    medalhao.material.opacity = 0.86 + Math.sin(t * 1.4) * 0.08;
    aneis.forEach((a, i) => { a.material.opacity = 0.3 + Math.sin(t * 1.8 + i * 1.3) * 0.16; });
    estelas.forEach((e, i) => {
      const alvo = e.aceso;
      e.brilho.material.opacity += ((alvo > 0.5 ? 0.5 + Math.sin(t * 2.4 + i) * 0.16 : 0.04) - e.brilho.material.opacity) * Math.min(1, dt * 2);
      e.placaMat.color.setScalar(alvo > 0.5 ? 1 : 0.38);
    });
    braseiros.forEach((b, i) => {
      b.nivel += ((b.alvo ?? 1) - b.nivel) * Math.min(1, dt * (b.alvo ? 1.6 : 0.55));   /* apaga devagar, uma a uma */
      const n = Math.max(0, b.nivel), trem = 0.88 + Math.sin(t * 11 + i * 2.7) * 0.14 + Math.sin(t * 23 + i) * 0.06;
      b.chama.visible = n > 0.03; b.chama.material.opacity = 0.95 * n;
      b.chama.scale.set(1.7 * n * trem, 2.8 * n * (2 - trem) * 0.72 + 0.6 * n, 1);
      b.brasa.material.color.setHSL(0.06, 1, 0.12 + 0.42 * n);
      b.luzChao.material.opacity = 0.34 * n * trem;
    });
    eryaNucleo.position.y = 1.35 + Math.sin(t * 1.5) * 0.14;
    eryaHalo.material.opacity = 0.72 + Math.sin(t * 1.5) * 0.16;
    eryaHalo.scale.set(3.5 + Math.sin(t * 1.5) * 0.35, 4.5 + Math.sin(t * 1.5) * 0.45, 1);
    luzErya.intensity = 0.85 + Math.sin(t * 1.5) * 0.2;
    luzSaida.material.opacity = 0.45 + Math.sin(t * 2) * 0.14;
    if (solNegro.visible) { raios.rotation.z = t * 0.05; coroaSol.material.opacity = 0.72 + Math.sin(t * 1.7) * 0.18; }
    const pos = poeiraGeo.attributes.position;
    for (let i = 0; i < NPOEIRA; i++) {
      let y = pos.getY(i) + dt * 0.22; if (y > 14) y = 0.4;
      pos.setY(i, y); pos.setX(i, pos.getX(i) + Math.sin(t * 0.6 + i) * dt * 0.12);
    }
    pos.needsUpdate = true;
    estandartes.forEach((e, i) => { e.rotation.z = Math.sin(t * 0.8 + i * 1.7) * 0.02; });
  }
  function update(dt) {
    const estaDentro = dentro();
    g.visible = estaDentro;
    if (!estaDentro) {
      if (run) { limpar(); run = null; hud.classList.add('hidden'); fogNormal(); }
      return;
    }
    fogDaSala();
    if (!run) { /* voltou para dentro sem corrida (recarregou): só a saída */
      run = { f: 0, mobLv: 1, onda: 3, espera: 0, fim: time, acabou: true, pago: true };
      if (temaAtual < 0) aplicarTema(0);
      hud.classList.remove('hidden');
    }
    animarSala(dt);
    /* parede da sala circular: ninguém atravessa a pedra */
    const dx = P.x - M.x, dz = P.z - (M.z - 2), dist = Math.hypot(dx, dz);
    if (dist > R - 1.6 && !P.dead) { const k = (R - 1.6) / dist; P.x = M.x + dx * k; P.z = M.z - 2 + dz * k; }
    if (P.dead) { if (meus().length) limpar(); hud.classList.add('hidden'); return; }
    const F = FAIXAS[run.f], falta = run.fim - time, v = vivos().length;
    if (!run.acabou) {
      if (falta <= 0) { sair('✴️ A marca se fechou e a sala o devolveu ao Limiar, com o que você já tinha pegado.'); return; }
      mecanicasChefe(dt);
      if (v === 0 && cristaisVivos().length === 0 && (run.espera -= dt) <= 0) {
        if (run.onda < 2) { onda(run.onda + 1); run.espera = 2.5; }
        else if (run.onda === 2) { if (run.f === 5) chamarChefe(); else chamarMini(); run.espera = 2.5; }
        else concluir();
      }
    }
    const ch = chefeVivo(), cristais = cristaisVivos().length;
    const fase = run.acabou ? 'limpo · saia pelo arco de luz ao sul'
      : run.onda < 0 ? 'preparando…'
      : run.onda < 3 ? `onda ${run.onda + 1} de 3 · 👾 ${v}`
      : run.f === 5 ? `Thornox Coroado${cristais ? ` · 🛡️ imune · 💠 cristais ${cristais}` : ' · coroa exposta!'}`
      : `${F.mini[1]} · 👾 ${v}`;
    hud.innerHTML = `✴️ <b>${F.nome}</b> <small>${F.min}–${F.max}</small> · ${fase}${run.acabou ? '' : ` · <b class="${falta < 60 ? 'pouco' : ''}">⏳ ${mmss(falta)}</b>`}`;
    const bb = document.getElementById('bossbar');
    hud.style.top = bb && !bb.classList.contains('hidden') ? (bb.getBoundingClientRect().bottom + 6) + 'px' : '';
    leaveT -= dt;
    const dS = Math.hypot(P.x - SAIDA_IN.x, P.z - SAIDA_IN.z);
    if (dS > 4.5) armada = true;
    if (leaveT <= 0 && armada && !P.dead && dS < 1.7) sair(run.acabou ? '✴️ Você saiu da Catacumba da Quinta Marca.' : '✴️ Você saiu da Catacumba da Quinta Marca no meio da faixa. O baú fica para quando limpar a faixa.');
  }
  function minimap(mg) {
    const W = mg.canvas.width, H = mg.canvas.height, s = Math.min(W, H) / (2 * R + 6), cx = W / 2, cz = H / 2;
    mg.fillStyle = '#100c18'; mg.fillRect(0, 0, W, H);
    mg.strokeStyle = C.css; mg.lineWidth = 2; mg.beginPath(); mg.arc(cx, cz, R * s, 0, TAU); mg.stroke();
    mg.strokeStyle = 'rgba(176,112,255,.7)'; mg.lineWidth = 1;
    for (const r of [8.5, 14.5, 21]) { mg.beginPath(); mg.arc(cx, cz + 2 * s, r * s, 0, TAU); mg.stroke(); }
    mg.fillStyle = '#f2c86a'; mg.fillRect(cx - 16 * s, cz - (R - 2) * s, 32 * s, 4);          /* a porta negra */
    mg.fillStyle = '#ffe9a0'; mg.beginPath(); mg.arc(cx + 3.4 * s, cz + (-R + 10.5) * s, 3, 0, TAU); mg.fill();   /* Erya */
    for (const m of meus()) if (!m.dead) {
      mg.fillStyle = m.qmPapel === 'cristal' ? '#c890ff' : m.qmPapel === 'chefe' || m.qmPapel === 'mini' ? '#ff4040' : '#ff9a9a';
      mg.beginPath(); mg.arc(cx + (m.x - M.x) * s, cz + (m.z - M.z) * s, m.qmPapel === 'chefe' ? 5 : m.qmPapel === 'cristal' ? 3.5 : 2.5, 0, TAU); mg.fill();
    }
    mg.fillStyle = '#fff'; mg.beginPath(); mg.arc(cx + (P.x - M.x) * s, cz + (P.z - M.z) * s, 3.5, 0, TAU); mg.fill();
    mg.fillStyle = '#ffe9c8'; mg.fillRect(cx - 4, cz + (R - 2) * s - 2, 8, 4);                 /* arco de saída */
    mg.textAlign = 'center'; mg.fillStyle = C.css; mg.font = 'bold 12px Georgia';
    mg.fillText(run ? `✴️ Quinta Marca · ${FAIXAS[run.f].nome}` : '✴️ Quinta Marca', W / 2, 14); mg.textAlign = 'left';
  }
  const api = { update, minimap, entrar, saida: SAIDA, C, FAIXAS, get correndo() { return !!(run && !run.acabou); } };
  MASMORRAS[C.zona] = api;

  // ---------------- o que vai para a Central das Masmorras (portal, enfeite e pregoeiro)
  const enfeite = (grp, brilho) => {   /* a quinta marca flutuando: anel, cinco pontas e o núcleo */
    const gg = new THREE.Group(); gg.position.set(0, 15.1, 0.3); grp.add(gg);
    const ouro = new THREE.MeshPhongMaterial({ color: 0xc8a050, specular: 0xfff0c0, shininess: 85, emissive: 0x2a1c06 });
    const anel = new THREE.Mesh(new THREE.TorusGeometry(1.85, 0.13, 8, 44), ouro); gg.add(anel);
    const anel2 = new THREE.Mesh(new THREE.TorusGeometry(1.45, 0.06, 6, 40), brilho); gg.add(anel2);
    for (let k = 0; k < 5; k++) { const a = -Math.PI / 2 + k / 5 * TAU;
      const ponta = new THREE.Mesh(new THREE.ConeGeometry(0.24, 0.95, 6), ouro);
      ponta.position.set(Math.cos(a) * 1.85, Math.sin(a) * 1.85, 0); ponta.rotation.z = a - Math.PI / 2; gg.add(ponta);
      const orbe = new THREE.Mesh(new THREE.OctahedronGeometry(0.17), brilho);
      orbe.position.set(Math.cos(a) * 1.32, Math.sin(a) * 1.32, 0.15); gg.add(orbe); }
    const nucleo = new THREE.Mesh(new THREE.OctahedronGeometry(0.5),
      new THREE.MeshPhongMaterial({ color: 0x2a1a4a, emissive: 0x6a3aff, specular: 0xd8c8ff, shininess: 90, flatShading: true }));
    nucleo.scale.set(0.75, 1.5, 0.75); gg.add(nucleo);
    const fenda = new THREE.Mesh(new THREE.BoxGeometry(0.09, 1.5, 0.09), brilho); gg.add(fenda);
    return t => { gg.rotation.y = Math.sin(t * 0.55) * 0.4; gg.position.y = 15.1 + Math.sin(t * 1.25) * 0.28;
      anel.rotation.z = t * 0.35; anel2.rotation.z = -t * 0.5; nucleo.rotation.y = t * 1.6; };
  };
  const DG = [{ id: C.zona, nome: C.nome, sub: 'seis faixas · 1–300 · Thornox Coroado', lv: 'Nv 1–300', lugar: 'A quinta marca · Erya espera',
    x: C.portal.x, z: C.portal.z, cor: C.cor, css: C.css, enfeite }];
  const PREG = {
    quintamarca: { nome: 'Arauto da Quinta Marca',
      fala: eu => {
        const q = P.dgSemana && P.dgSemana.quintamarca, melhor = q && typeof q === 'object' ? q.melhor : -1;
        return `🎩 <b>Chegue mais, ${eu}, mas chegue devagar.</b> Atrás desta porta ficam os túneis sob a <b>Cidade sem Nome</b> e a porta de pedra negra onde se lê: <i>“Aqui repousa aquilo que não deveria ter sido criado.”</i><br><br>` +
          `São <b>seis faixas</b>, uma para cada símbolo gravado na parede: <b>Túneis Antigos (1–50)</b>, <b>Luz (51–100)</b>, <b>Sombra (101–150)</b>, <b>Memória (151–200)</b>, <b>Vazio (201–250)</b> e <b>Escolha (251–300)</b>, onde espera o <b>Thornox Coroado</b> — ele antecipa cada golpe, e o alvo é a <b>coroa</b>.<br><br>` +
          `Cada faixa: <b>3 ondas</b> e o guardião, em <b>15 minutos</b>, sozinho. Faixa acima do seu nível fica <b>trancada</b>. O baú cheio vale <b>${BAUS_DIA} vezes por dia</b> em cada faixa.` +
          (melhor >= 0 ? `<br><small>Você já limpou até a faixa <b>${FAIXAS[melhor].nome}</b>.</small>` : '') +
          `<br><small>Lá dentro, uma presença espera perto da porta. Ela diz que você demorou.</small>`;
      },
      ops: () => FAIXAS.map((F, i) => ({
        label: `${P.lv >= F.min ? '✴️' : '🔒'} ${F.nome} · ${F.min}–${F.max}${P.lv >= F.min ? '' : ` (pede nível ${F.min})`}`,
        fn: () => { entrar(i); } })) },
  };
  return { DG, PREG, api, FAIXAS };
})();
