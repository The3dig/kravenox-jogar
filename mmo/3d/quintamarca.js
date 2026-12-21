// =====================================================================
//  ✴️ CATACUMBA DA QUINTA MARCA — V2 CORREDORES (21/12/2026)
//  quintamarca-v2-corredores
//  Do livro Reino Quebrado II, caps. 1-2 ("A Cidade sem Nome" e
//  "O Irmão que Morreu"): os túneis sob a Cidade sem Nome, a porta
//  enorme de pedra negra com a quinta marca, a inscrição "Aqui repousa
//  aquilo que não deveria ter sido criado", Erya esperando ("Você
//  demorou.") e o falso Thornox de coroa de ossos, que antecipa cada
//  golpe: o alvo é a coroa, e vencer é libertar.
//
//  V2 (pedido do Rone depois de jogar a v1): nada de sala redonda só
//  matando onda. Agora é uma masmorra de verdade, com planta própria:
//  vestíbulo sul (estelas + placa da marca) → grades → corredor com
//  curva e alcova → câmara do objetivo da faixa → a porta enorme de
//  pedra negra que sobe → corredor do guardião → câmara do chefe ao
//  norte (medalhão, sol negro, Erya, baú). Cada faixa tem um objetivo
//  além de matar, ligado ao símbolo dela, e a porta só abre com ele:
//    Túneis  = placas de símbolos na ordem gravada (erro chama bicho)
//    Luz     = carregar a luz do braseiro-fonte aos braseiros apagados
//    Sombra  = ouvir os sinos e repetir a sequência pisando
//    Memória = ver a sequência nas placas e repetir pisando
//    Vazio   = acender os 4 pilares ao mesmo tempo (apagam com o tempo,
//              tochas do corredor apagam uma a uma, chão marcado fere)
//    Escolha = pagar o preço na placa dourada OU lutar na violeta
//  Monstros "vestidos": base forte do jogo + tint da faixa em material
//  clonado, sombra de contato, halo, anel no chão e, no mini/chefe,
//  fragmentos orbitando, auréola rachada e cristais nas costas.
//  HUD pequena na coluna da direita, abaixo do minimapa, 2 linhas:
//  faixa + tempo e o objetivo em 1 linha. Sem banner no meio da tela.
//
//  Seis faixas no pregoeiro da Central das Masmorras do Limiar:
//  1-50 Túneis Antigos, 51-100 Luz, 101-150 Sombra, 151-200 Memória,
//  201-250 Vazio, 251-300 Escolha (Thornox Coroado). Solo, 15 min,
//  baú cheio 2x/dia por faixa (depois 25%). Sala fora do mapa
//  (x=2400, z=TZ), planta estreita em x e comprida em z. Reversível
//  removendo este arquivo dos index e as linhas marcadas em
//  central.js/game3d.js. Não mexe em contas, save (só o contador do
//  baú em P.dgSemana.quintamarca, que já salva) nem economia.
//  Sem ossário: parede de caveiras é só das Catacumbas do Ossário;
//  aqui a pedra negra é lisa e os símbolos acendem por faixa.
// =====================================================================
'use strict';
const QuintaMarca = (() => {
  if (typeof MASMORRAS === 'undefined' || typeof ZONAS_EXTRA === 'undefined') return null;
  const VERSAO = 'quintamarca-v2-corredores';
  const LIM = typeof Catacumba !== 'undefined' && Catacumba && Catacumba.LIM ? Catacumba.LIM : { x: 2080, z: 1700 };
  const num = n => Math.round(n).toLocaleString('pt-BR');
  const mmss = s => { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
  const salvar = () => { try { save(); } catch (e) { } };
  const C = { zona: 'quintamarca', x: 2400, r: 58, nome: 'Catacumba da Quinta Marca', icone: '✴️', musica: 'semNome', portal: { x: 100, z: -40 }, cor: 0xf2c86a, css: '#f2c86a' };
  const TEMPO = 15 * 60, BAUS_DIA = 2;

  // ---------------- as seis faixas (tema, objetivo e monstros de cada símbolo)
  // tipos/mini: [tipo, nome, base forte que já existe no jogo]. A base é
  // "vestida" com a cor da faixa (ver vestir()); o nome e o tamanho são daqui.
  const FAIXAS = [
    { min: 1, max: 50, nome: 'Túneis Antigos', sim: 'tunel', cor: 0xd8b878, css: '#d8b878', fog: 0x14101c, hemi: [0xcfc0a8, 0x2a2018, 0.95], luz: 0xffc878, tochas: 1,
      objetivo: 'Pise nas placas na ordem dos símbolos',
      tipos: [['qm_serpe_tunel', 'Serpe dos Túneis', 'serpe'], ['qm_besouro_tunel', 'Besouro de Pedra Negra', 'besouro'], ['qm_raiz_tunel', 'Raiz dos Túneis', 'raizPetra']],
      mini: ['qm_guardiao_tunel', 'Guardião dos Túneis Antigos', 'cataGuardiao'],
      erya: 'Você demorou. Os túneis lembram de você, mesmo que você não lembre deles.' },
    { min: 51, max: 100, nome: 'Luz', sim: 'luz', cor: 0xffe9a0, css: '#ffe9a0', fog: 0x2a2114, hemi: [0xffe8c0, 0x3a2a18, 1.25], luz: 0xffd98a, tochas: 1,
      objetivo: 'Carregue a luz aos braseiros apagados',
      tipos: [['qm_lume_luz', 'Lume da Primeira Luz', 'lumeErrante'], ['qm_fragmento_luz', 'Fragmento de Luz', 'esfera'], ['qm_cristal_luz', 'Cristal da Luz', 'cristalVivo']],
      mini: ['qm_guardiao_luz', 'Guardião da Luz', 'cristalizado'],
      erya: 'A luz não pergunta quem você é. Ela só mostra. Cuidado com o que ela mostra.' },
    { min: 101, max: 150, nome: 'Sombra', sim: 'sombra', cor: 0x8a7aff, css: '#a894ff', fog: 0x0c0a18, hemi: [0x8a84c8, 0x14102a, 0.8], luz: 0x9a86ff, tochas: 0.55,
      objetivo: 'Ouça os sinos e repita a sequência',
      tipos: [['qm_sombra', 'Sombra da Quinta Marca', 'sombraFonte'], ['qm_sussurro_sombra', 'Sussurro da Sombra', 'sussurro'], ['qm_dama_sombra', 'Dama da Sombra', 'damaSemOlhos']],
      mini: ['qm_guardiao_sombra', 'Guardião da Sombra', 'cataSacerdote'],
      erya: 'A sombra dele já passou por aqui. Ela anda antes dele, como um aviso.' },
    { min: 151, max: 200, nome: 'Memória', sim: 'memoria', cor: 0x7ad8e8, css: '#7ad8e8', fog: 0x0e1a22, hemi: [0xa8d8e8, 0x16242e, 0.95], luz: 0x8ad8f0, tochas: 0.8,
      objetivo: 'Veja a sequência e repita nas placas',
      tipos: [['qm_memoria', 'Memória da Cidade sem Nome', 'memoria'], ['qm_memoria_afogada', 'Memória Afogada da Marca', 'memoriaAfogada'], ['qm_eco_memoria', 'Eco da Memória', 'ecoCidade']],
      mini: ['qm_soldado_memoria', 'Soldado da Memória', 'guardiaoBrancoRio'],
      erya: 'Eu lembro de quando vocês ainda não existiam. Não tenha medo de lembrar também.' },
    { min: 201, max: 250, nome: 'Vazio', sim: 'vazio', cor: 0xb070ff, css: '#c890ff', fog: 0x08060f, hemi: [0x6a5a9a, 0x0c0818, 0.68], luz: 0xa070ff, tochas: 0,
      objetivo: 'Acenda os 4 pilares ao mesmo tempo',
      tipos: [['qm_eco_vazio', 'Eco do Vazio', 'ecoCinza'], ['qm_sentinela_vazio', 'Sentinela do Vazio', 'sentinelaMuralha'], ['qm_larva_vazio', 'Larva do Vazio', 'larvaAbismo']],
      mini: ['qm_guardiao_vazio', 'Guardião do Vazio', 'cataRei'],
      erya: 'As tochas apagam quando ele está perto. Não é o vento. Nunca foi o vento.' },
    { min: 251, max: 300, nome: 'Escolha', sim: 'escolha', cor: 0xf2c86a, css: '#f2c86a', fog: 0x100a14, hemi: [0xd8c8a8, 0x1c1220, 0.9], luz: 0xf2c86a, tochas: 0.4,
      objetivo: 'Escolha: pague o preço ou lute',
      tipos: [['qm_guarda_escolha', 'Guarda da Escolha', 'guardaEspinhos'], ['qm_sombra_escolha', 'Sombra da Escolha', 'sombraFonte'], ['qm_lume_escolha', 'Lume da Escolha', 'lumeErrante']],
      mini: ['qm_guardiao_escolha', 'Guardião da Escolha', 'cataSacerdote'],
      erya: 'Ele não é o Thornox. É o que acontece quando ninguém consegue salvá-lo. Quebre a coroa, não ele.' },
  ];
  const SIMBOLOS = ['luz', 'sombra', 'memoria', 'vazio', 'escolha'];
  const SIM_NOME = { tunel: 'os Túneis', luz: 'a Luz', sombra: 'a Sombra', memoria: 'a Memória', vazio: 'o Vazio', escolha: 'a Escolha' };
  const SIM_ICONE = { luz: '☀️', sombra: '🌙', memoria: '🌀', vazio: '⬛', escolha: '✴️' };

  // ---------------- escala por nível (âncoras do próprio jogo: campo, Catacumbas e Fendas)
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
    else { x.beginPath(); x.moveTo(0, s * 0.72); x.quadraticCurveTo(0, s * 0.1, -s * 0.48, -s * 0.55); x.stroke();
      x.beginPath(); x.moveTo(0, s * 0.72); x.quadraticCurveTo(0, s * 0.1, s * 0.48, -s * 0.55); x.stroke();
      x.beginPath(); x.arc(-s * 0.5, -s * 0.62, s * 0.1, 0, TAU); x.fill();
      x.beginPath(); x.arc(s * 0.5, -s * 0.62, s * 0.1, 0, TAU); x.fill();
      x.beginPath(); x.arc(0, s * 0.05, s * 0.12, 0, TAU); x.fill(); }
    x.restore();
  }
  function texturaSimbolo(sim, corCss) {
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
    const g = x.createRadialGradient(128, 118, 10, 128, 128, 150);
    g.addColorStop(0, '#241f30'); g.addColorStop(0.75, '#16121f'); g.addColorStop(1, '#0c0913');
    x.fillStyle = g; x.fillRect(0, 0, 256, 256);
    x.strokeStyle = 'rgba(216,184,120,.55)'; x.lineWidth = 5; x.strokeRect(14, 14, 228, 228);
    x.strokeStyle = 'rgba(216,184,120,.22)'; x.lineWidth = 2; x.strokeRect(26, 26, 204, 204);
    desenhaSimbolo(x, sim, 128, 128, 92, 'rgba(0,0,0,.85)');
    desenhaSimbolo(x, sim, 128, 125, 92, corCss);
    const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; return t;
  }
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
    x.lineWidth = s * 0.09; x.beginPath(); x.moveTo(0, -s * 0.42); x.lineTo(0, s * 0.42); x.stroke();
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
  function texturaMedalhao() {
    const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d');
    x.clearRect(0, 0, 1024, 1024);
    const cores = ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff', '#f2c86a'];
    for (const [r, w, cor] of [[486, 7, 'rgba(216,184,120,.9)'], [452, 3, 'rgba(216,184,120,.5)'], [330, 5, 'rgba(176,112,255,.75)'], [300, 2, 'rgba(216,184,120,.45)'], [150, 4, 'rgba(216,184,120,.8)']]) {
      x.strokeStyle = cor; x.lineWidth = w; x.shadowColor = cor; x.shadowBlur = 10;
      x.beginPath(); x.arc(512, 512, r, 0, TAU); x.stroke(); }
    SIMBOLOS.forEach((sim, i) => { const a = -Math.PI / 2 + i / 5 * TAU;
      desenhaSimbolo(x, sim, 512 + Math.cos(a) * 390, 512 + Math.sin(a) * 390, 62, cores[i], 0.95); });
    for (let k = 0; k < 40; k++) { const a = k / 40 * TAU;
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
    add(new THREE.CylinderGeometry(0.52, 0.95, 1.5, 20, 1, true), arm2, 0, 0.75, 0);
    add(new THREE.LatheGeometry([[0.01, 1.35], [0.5, 1.4], [0.58, 1.95], [0.66, 2.5], [0.6, 2.95], [0.38, 3.2], [0.01, 3.28]].map(([x, y]) => new THREE.Vector2(x, y)), 24), arm, 0, 0, 0);
    add(new THREE.TorusGeometry(0.56, 0.055, 8, 28).rotateX(Math.PI / 2), ouro, 0, 1.48, 0);
    const peito = add(new THREE.OctahedronGeometry(0.17), new THREE.MeshBasicMaterial({ color: 0xb070ff, toneMapped: false }), 0, 2.55, 0.6); peito.scale.set(0.8, 1.5, 0.5); r.peito = peito;
    for (const s of [-1, 1]) {
      const om = add(new THREE.SphereGeometry(0.42, 18, 12), arm2, s * 0.72, 3.02, 0); om.scale.set(1.15, 0.72, 1.15);
      add(new THREE.TorusGeometry(0.4, 0.045, 6, 22).rotateX(Math.PI / 2.4), ouro, s * 0.74, 2.92, 0);
      const br = new THREE.Group(); br.position.set(s * 0.78, 2.9, 0); g.add(br);
      add(new THREE.CapsuleGeometry(0.16, 0.72, 4, 12), arm, 0, -0.5, 0, br);
      add(new THREE.SphereGeometry(0.17, 12, 10), arm2, 0, -1.02, 0.04, br);
      br.rotation.z = s * 0.22; (r.bracos = r.bracos || []).push(br);
    }
    const esp = new THREE.Group(); esp.position.set(0, -1.05, 0.1); esp.rotation.x = 0.5; r.bracos[1].add(esp);
    add(new THREE.CylinderGeometry(0.045, 0.045, 0.42, 8), ouro, 0, 0.1, 0, esp);
    add(new THREE.BoxGeometry(0.42, 0.07, 0.1), ouro, 0, 0.34, 0, esp);
    const lam = add(new THREE.CylinderGeometry(0.001, 0.09, 1.9, 4), new THREE.MeshPhongMaterial({ color: 0x2a2438, specular: 0xc8b8ff, shininess: 95, flatShading: true }), 0, 1.3, 0, esp); lam.scale.z = 0.32;
    add(new THREE.CylinderGeometry(0.2, 0.26, 0.3, 14), arm2, 0, 3.32, 0);
    const cab = add(new THREE.SphereGeometry(0.34, 22, 16), arm, 0, 3.68, 0); cab.scale.set(0.92, 1.12, 0.98);
    add(new THREE.CylinderGeometry(0.36, 0.4, 0.34, 18, 1, true, -0.9, 1.8), arm2, 0, 3.6, 0.02);
    const olhoM = new THREE.MeshBasicMaterial({ color: 0x7a4aff, toneMapped: false });
    for (const s of [-1, 1]) { const o = add(new THREE.SphereGeometry(0.045, 10, 8), olhoM, s * 0.13, 3.72, 0.3); o.scale.set(1.6, 0.7, 0.5); }
    const coroa = new THREE.Group(); coroa.position.y = 4.02; coroa.rotation.x = -0.1; g.add(coroa); r.coroa = coroa;
    add(new THREE.TorusGeometry(0.34, 0.07, 8, 26).rotateX(Math.PI / 2), osso, 0, 0, 0, coroa);
    for (let k = 0; k < 7; k++) { const a = k / 7 * TAU, alt = 0.42 + (k % 2) * 0.22;
      const p = add(new THREE.ConeGeometry(0.075, alt, 7), osso, Math.sin(a) * 0.34, alt / 2 + 0.04, Math.cos(a) * 0.34, coroa);
      p.rotation.set(Math.cos(a) * 0.22, 0, -Math.sin(a) * 0.22); }
    const gema = add(new THREE.OctahedronGeometry(0.11), new THREE.MeshBasicMaterial({ color: 0xb070ff, toneMapped: false }), 0, 0.16, 0.36, coroa); r.gema = gema;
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
    [[0, 1.75, 0, 0.5, 1.9, 0], [-0.55, 1.15, 0.25, 0.3, 1.1, 0.4], [0.55, 1.3, -0.2, 0.34, 1.3, -0.35], [0.15, 1.0, 0.55, 0.24, 0.85, 0.25]].forEach(([x, y, z, raio, alt, incl]) => {
      const c = new THREE.Mesh(new THREE.ConeGeometry(raio, alt, 6), cm); c.position.set(x, y, z); c.rotation.z = incl; c.castShadow = true; g.add(c); });
    const nucleo = new THREE.Mesh(new THREE.OctahedronGeometry(0.3), new THREE.MeshBasicMaterial({ color: 0xd8b8ff, toneMapped: false }));
    nucleo.position.y = 1.9; g.add(nucleo);
    r.h = 3.1;
    r.anim = (m, t) => { nucleo.rotation.y = t * 2; nucleo.position.y = 1.9 + Math.sin(t * 2.2 + m.seed) * 0.12; cm.emissiveIntensity = 0.85 + Math.sin(t * 3 + m.seed) * 0.3; };
    return r;
  }

  // ---------------- vestir a base: tint da faixa + presença (sombra, halo, anel)
  // NUNCA mexe no material compartilhado: clona tudo o que tinge e guarda
  // para dispose no limpar(). O anim original roda primeiro (o flash de
  // golpe mora nele); depois reaplicamos o tint que o anim do modelo IA
  // reseta e mexemos nos enfeites orbitando.
  const SPR_BASE = { serpe: ['e_sombra', 1.2], besouro: ['e_larvaCristal', 1.5], raizPetra: ['e_raizRast', 2.6],
    lumeErrante: ['e_fragmento', 2.2], esfera: ['e_fragmento', 2.0], cristalVivo: ['e_fragmento', 3.0],
    sombraFonte: ['e_sombra', 3.4], sussurro: ['e_eco', 2.2], damaSemOlhos: ['e_eco', 2.7],
    memoria: ['e_eco', 2.4], memoriaAfogada: ['e_eco', 2.6], ecoCidade: ['e_eco', 2.4],
    ecoCinza: ['e_eco', 2.2], sentinelaMuralha: ['e_sentinela', 3.0], larvaAbismo: ['e_larvaLonga', 2.8],
    guardaEspinhos: ['e_sentinela', 3.6], cataGuardiao: ['e_sentinela', 3.8], cataSacerdote: ['e_sentinela', 3.4],
    cataRei: ['e_sentinela', 4.2], guardiaoBrancoRio: ['e_sentinela', 4.4], cristalizado: ['e_fragmento', 4.6] };
  function vestir(tipo, base, F, grande) {
    return (r, mt) => {
      const clones = [], geos = [];
      let ia = false;
      if (base === 'cristalizado' && typeof ModelosIA !== 'undefined' && ModelosIA.has('cristalizado')) {
        ModelosIA.mob('cristalizado', r); ia = true;                    // Meshy, só o mini da Luz
      } else if (typeof Modelos3D !== 'undefined' && Modelos3D.has(tipo)) {
        Modelos3D.mob(tipo, r);                                         // baseOf lê MOBDEF[tipo].base; SPR_MOBS[tipo].h dá o tamanho
      } else if (typeof SpriteKit !== 'undefined' && SpriteKit.ready && typeof SPR_MOBS !== 'undefined' && SPR_MOBS[tipo] && typeof spriteMob === 'function') {
        spriteMob(tipo, r);                                             // modo desenho continua funcionando
      } else if (typeof Modelos3D !== 'undefined' && Modelos3D.has(base === 'cristalizado' ? 'cristalVivo' : base)) {
        Modelos3D.mob(base === 'cristalizado' ? 'cristalVivo' : base, r);
      }
      if (!r.anim) { /* nenhum modelo disponível: corpo de cristal da faixa, nunca invisível */
        const H0 = (SPR_BASE[base] || [null, 2])[1];
        const corpoM = new THREE.MeshPhongMaterial({ color: F.cor, emissive: new THREE.Color(F.cor).multiplyScalar(0.3), flatShading: true, shininess: 70 });
        const corpo = new THREE.Mesh(new THREE.ConeGeometry(H0 * 0.34, H0, 7), corpoM); corpo.position.y = H0 / 2; r.g.add(corpo);
        const olho = new THREE.Mesh(new THREE.OctahedronGeometry(H0 * 0.14), new THREE.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }));
        olho.position.set(0, H0 * 0.78, H0 * 0.22); r.g.add(olho);
        r.h = H0; r.mats = [corpoM]; r.anim = (m, t) => { corpo.rotation.y = t * 1.2 + m.seed; olho.position.y = H0 * 0.78 + Math.sin(t * 3 + m.seed) * 0.08; };
      }
      const H = (typeof SPR_MOBS !== 'undefined' && SPR_MOBS[tipo] && SPR_MOBS[tipo].h) || r.h || 2;
      const cor = new THREE.Color(F.cor);
      const tint = cor.clone().lerp(new THREE.Color(0xffffff), grande ? 0.28 : 0.42);
      const iaMats = [];
      r.g.traverse(o => {
        if (!o.material) return;
        const lista = Array.isArray(o.material) ? o.material : [o.material];
        const novos = lista.map(m0 => {
          if (!m0 || !m0.color || m0.isMeshBasicMaterial) return m0;    // glow por vértice fica como é
          const m = m0.clone(); clones.push(m);
          if (m.vertexColors) { m.color.copy(tint); iaMats.push(m); }   // cor por vértice × tint = faixa
          else m.color.lerp(cor, grande ? 0.34 : 0.26);
          if (m.emissive) { m.emissive.copy(cor).multiplyScalar(0.16); m.userData.em = m.emissive.getHex(); }
          return m;
        });
        o.material = Array.isArray(o.material) ? novos : novos[0];
        if (o.isMesh && grande) o.castShadow = true;                    // mini/chefe projeta até no celular
      });
      r.mats = (r.mats || []).filter(m => m && m.emissive && clones.includes(m));
      for (const m of clones) if (m.emissive && !r.mats.includes(m)) r.mats.push(m);
      // presença: sombra de contato (o celular não projeta a dos comuns), anel e halo da faixa
      const enfeite = new THREE.Group(); r.g.add(enfeite);
      const geoSombra = new THREE.CircleGeometry(grande ? 1.5 : 0.95, 24).rotateX(-Math.PI / 2); geos.push(geoSombra);
      const sombra = new THREE.Mesh(geoSombra, new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.42, depthWrite: false }));
      sombra.position.y = 0.06; enfeite.add(sombra); clones.push(sombra.material);
      const geoAnel = new THREE.RingGeometry(grande ? 1.35 : 0.85, grande ? 1.6 : 1.05, 36).rotateX(-Math.PI / 2); geos.push(geoAnel);
      const anel = new THREE.Mesh(geoAnel, new THREE.MeshBasicMaterial({ color: F.cor, transparent: true, opacity: 0.55, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
      anel.position.y = 0.08; enfeite.add(anel); clones.push(anel.material);
      const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: F.cor, transparent: true, opacity: grande ? 0.4 : 0.26, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
      halo.scale.set(H * 1.15, H * 1.15, 1); halo.position.y = H * 0.55; enfeite.add(halo); clones.push(halo.material);
      let fragmentos = null, aureola = null;
      if (grande) {
        fragmentos = new THREE.Group(); fragmentos.position.y = H * 0.62; enfeite.add(fragmentos);
        const fragM = new THREE.MeshBasicMaterial({ color: F.cor, toneMapped: false }); clones.push(fragM);
        for (let k = 0; k < 5; k++) { const geo = new THREE.OctahedronGeometry(0.16); geos.push(geo);
          const f = new THREE.Mesh(geo, fragM); const a = k / 5 * TAU;
          f.position.set(Math.sin(a) * (H * 0.34), Math.sin(k * 2.1) * 0.3, Math.cos(a) * (H * 0.34)); fragmentos.add(f); }
        aureola = new THREE.Group(); aureola.position.y = H + 0.35; aureola.rotation.x = 0.32; enfeite.add(aureola);
        const ouroM2 = new THREE.MeshBasicMaterial({ color: 0xffd98a, toneMapped: false }); clones.push(ouroM2);
        for (let k = 0; k < 3; k++) { const geo = new THREE.TorusGeometry(0.62, 0.045, 6, 20, Math.PI * 0.52).rotateX(Math.PI / 2); geos.push(geo);
          const arco = new THREE.Mesh(geo, ouroM2); arco.rotation.y = k / 3 * TAU + 0.3; aureola.add(arco); }   // auréola rachada
        const crisM = new THREE.MeshPhongMaterial({ color: F.cor, emissive: cor.clone().multiplyScalar(0.45), flatShading: true, shininess: 80 }); clones.push(crisM);
        for (let k = 0; k < 3; k++) { const geo = new THREE.ConeGeometry(0.16, 0.85 - k * 0.16, 6); geos.push(geo);
          const cr = new THREE.Mesh(geo, crisM); cr.position.set((k - 1) * 0.34, H * 0.72, -H * 0.17); cr.rotation.x = -0.5; enfeite.add(cr); }   // cristais nas costas
      }
      const animBase = r.anim;
      r.anim = (m, t) => {
        animBase(m, t);                                                  // flash e passo moram no anim original
        if (ia) for (const mm of iaMats) mm.color.copy(m.enraged ? tint.clone().lerp(new THREE.Color(0xff4040), 0.5) : tint);
        anel.rotation.y = t * 0.7; anel.material.opacity = 0.42 + Math.sin(t * 3 + m.seed) * 0.16;
        halo.material.opacity = (grande ? 0.36 : 0.24) + Math.sin(t * 2.4 + m.seed) * 0.08;
        if (fragmentos) { fragmentos.rotation.y = t * 1.5 + m.seed; fragmentos.position.y = H * 0.62 + Math.sin(t * 2 + m.seed) * 0.14; }
        if (aureola) aureola.rotation.y = t * 0.9;
      };
      r.qmDispose = () => { for (const m of clones) if (m.dispose) m.dispose(); for (const geo of geos) if (geo.dispose) geo.dispose(); };
      return r;
    };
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
      speed: o.objeto ? 0 : o.chefe ? 3.1 : o.mini ? 2.7 : 2.9,
      aggro: o.objeto ? 0 : o.mini ? 18 : 15,                       // sem linha de visão: aggro curto, spawn por sala
      rad: o.chefe ? 1.6 : o.mini ? 1.05 : o.objeto ? 0.9 : 0.5,
      xp: 0, zeny: [1, 1], respawn: 1e9, drops: [],
      ...(o.mini ? { mini: true } : {}), ...(o.objeto ? { objeto: true } : {}) };
    if (typeof SPR_MOBS !== 'undefined') {
      if (t === 'qm_thornox') SPR_MOBS[t] = { img: 'e_semRosto', h: 5.2 };
      else if (t === 'qm_cristal_coroa') SPR_MOBS[t] = { img: 'e_fragmento', h: 3.0, float: true };
      else { const [img, hBase] = SPR_BASE[o.base] || ['e_eco', 2.2];
        SPR_MOBS[t] = { img, h: Math.min(o.mini ? 5.6 : 3.4, hBase * (o.mini ? 1.3 : 1.12)), ...(o.base === 'lumeErrante' || o.base === 'sussurro' || o.base === 'memoria' ? { float: true } : {}) }; }
    }
    if (o.base) MOBDEF[t].modelo = vestir(t, o.base, o.faixa, !!o.mini);
  }
  MOBDEF.qm_thornox.modelo = (r, mt) => { modeloThornox(r);
    const enfeite = new THREE.Group(); r.g.add(enfeite);
    const sombra = new THREE.Mesh(new THREE.CircleGeometry(1.9, 28).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.45, depthWrite: false }));
    sombra.position.y = 0.06; enfeite.add(sombra);
    const anel = new THREE.Mesh(new THREE.RingGeometry(1.7, 2.0, 40).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: 0xb070ff, transparent: true, opacity: 0.6, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
    anel.position.y = 0.08; enfeite.add(anel);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xb070ff, transparent: true, opacity: 0.42, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    halo.scale.set(7.5, 7.5, 1); halo.position.y = 2.6; enfeite.add(halo);
    const fragmentos = new THREE.Group(); fragmentos.position.y = 3.1; enfeite.add(fragmentos);
    const fragM = new THREE.MeshBasicMaterial({ color: 0xf2c86a, toneMapped: false });
    for (let k = 0; k < 6; k++) { const f = new THREE.Mesh(new THREE.OctahedronGeometry(0.2), fragM); const a = k / 6 * TAU;
      f.position.set(Math.sin(a) * 1.9, Math.sin(k * 1.7) * 0.4, Math.cos(a) * 1.9); fragmentos.add(f); }
    const aureola = new THREE.Group(); aureola.position.y = 5.25; aureola.rotation.x = 0.3; enfeite.add(aureola);
    const ouroM2 = new THREE.MeshBasicMaterial({ color: 0xffd98a, toneMapped: false });
    for (let k = 0; k < 3; k++) { const arco = new THREE.Mesh(new THREE.TorusGeometry(0.78, 0.055, 6, 22, Math.PI * 0.52).rotateX(Math.PI / 2), ouroM2);
      arco.rotation.y = k / 3 * TAU + 0.3; aureola.add(arco); }
    const animBase = r.anim;
    r.anim = (m, t) => { animBase(m, t); fragmentos.rotation.y = t * 1.4; aureola.rotation.y = t * 0.8;
      anel.rotation.y = -t * 0.6; halo.material.opacity = 0.36 + Math.sin(t * 2.2) * 0.1; };
    r.qmDispose = () => { enfeite.traverse(o => { if (o.material && o.material.dispose) o.material.dispose(); if (o.geometry && o.geometry.dispose) o.geometry.dispose(); }); };
    return r; };
  MOBDEF.qm_cristal_coroa.modelo = modeloCristal;

  // ---------------- a planta: retângulos andáveis (salas + corredores + portas)
  // Coordenadas locais (centro da masmorra = 0,0; norte = -z). Fora de todos
  // os retângulos = parede. Os retângulos se sobrepõem nas junções para a
  // passagem não fechar com o raio do personagem/monstro.
  const PLANTA = [
    { id: 'vestibulo', r: [-10, 36, 10, 52] },
    { id: 'porta1', r: [-3.5, 30, 3.5, 38] },
    { id: 'corr1', r: [-3.5, 13, 3.5, 32] },
    { id: 'curva', r: [-15, 11, 3.5, 18] },
    { id: 'corr1b', r: [-15, -2, -8, 13] },
    { id: 'camara1', r: [-18, -16, 0, 0] },
    { id: 'porta2', r: [-2, -10.5, 6, -2.5] },
    { id: 'corr2', r: [4, -36, 11, -2] },
    { id: 'chefe', r: [-14, -52, 14, -34] },
  ];
  const RETS = PLANTA.map(p => p.r);
  const dentroRet = (lx, lz, margem = 0) => RETS.some(([x1, z1, x2, z2]) => lx >= x1 + margem && lx <= x2 - margem && lz >= z1 + margem && lz <= z2 - margem);
  const M = { i: C.zona, mina: true, zona: C.zona, quintamarca: true, x: C.x, z: TZ, y: 0, r: C.r };
  ZONAS_EXTRA.push(M);
  if (typeof ZONES !== 'undefined') ZONES[C.zona] = { name: C.nome, music: C.musica };
  const SAIDA = { x: LIM.x + C.portal.x - 18, z: LIM.z + C.portal.z };
  const ENTRADA = { x: M.x, z: M.z + 48 };
  const SAIDA_IN = { x: M.x, z: M.z + 50.2 };
  const OBS = [];   // enfeites sólidos próprios (nada de addOb permanente)
  let temaAtual = -1;
  const ob = (x, z, r, faixa = null) => OBS.push({ x, z, r, faixa });   /* faixa: obstáculo só existe na faixa dele (cenário do objetivo) */

  // portas: colisão funda (>= 2,4 m, o dash não tunela) até a folha abrir > 0,7
  const porta1 = { aberta: 0, abrir: false, ret: [-3.5, 32.8, 3.5, 35.2] };   // grades do vestíbulo
  const porta2 = { aberta: 0, abrir: false, ret: [0.8, -10.5, 3.6, -2.5] };   // pedra negra enorme
  function bloqueia(x, z, r = 0.45) {
    const lx = x - M.x, lz = z - M.z;
    if (!dentroRet(lx, lz, Math.min(r, 0.9))) return true;
    for (const p of [porta1, porta2]) {
      if (p.aberta > 0.7) continue;
      const [x1, z1, x2, z2] = p.ret;
      if (lx > x1 - r && lx < x2 + r && lz > z1 - r && lz < z2 + r) return true;
    }
    for (const o of OBS) { if (o.faixa !== null && o.faixa !== temaAtual) continue; if (Math.hypot(lx - o.x, lz - o.z) < o.r + r) return true; }
    return false;
  }
  function camFora(x, z, y) {
    const lx = x - M.x, lz = z - M.z;
    if (Math.abs(lx) > 24 || lz < -58 || lz > 58) return false;
    if (y > 7.4) return true;                                    // teto
    return !dentroRet(lx, lz, -0.4);                             // parede (folga pequena p/ não tremer)
  }

  // ---------------- construção (uma vez; visible=false fora da masmorra)
  const g = new THREE.Group(); g.position.set(M.x, 0, M.z); g.visible = false; scene.add(g);
  const pedraNegra = (rep, tom) => PM('pedra_necropole.jpg', rep, tom, { emissive: new THREE.Color(tom).multiplyScalar(0.16), emissiveMap: photo('pedra_necropole.jpg', rep) });
  const pedraTemplo = (rep, tom) => PM('pedra_templo.jpg', rep, tom, { emissive: new THREE.Color(tom).multiplyScalar(0.14), emissiveMap: photo('pedra_templo.jpg', rep) });
  const ouroM = new THREE.MeshPhongMaterial({ color: 0xb08a40, specular: 0xffe0a0, shininess: 75, emissive: 0x241806 });
  const obsidiana = new THREE.MeshPhongMaterial({ color: 0x16121f, specular: 0x7a68b8, shininess: 65 });
  const add = (geo, mat, x, y, z, ry = 0) => { const o = new THREE.Mesh(geo, mat); o.position.set(x, y, z); o.rotation.y = ry; o.castShadow = true; o.receiveShadow = true; g.add(o); return o; };
  const semSombra = o => { o.castShadow = false; return o; };

  /* chão: lajes instanciadas sobre a planta (1 desenho) + base escura embaixo */
  semSombra(add(new THREE.BoxGeometry(46, 0.1, 116), pedraNegra([12, 30], new THREE.Color(0.3, 0.29, 0.4)), -2, -0.12, 0));
  {
    const lajes = [];
    for (let x = -20; x <= 16; x += 4) for (let z = -54; z <= 54; z += 4) if (dentroRet(x, z, -1)) lajes.push([x, z]);
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(3.92, 0.14, 3.92), pedraTemplo([1, 1], new THREE.Color(0.52, 0.5, 0.62)), lajes.length);
    const m4 = new THREE.Matrix4(), cor = new THREE.Color();
    lajes.forEach(([x, z], i) => { m4.makeTranslation(x, 0.02, z); im.setMatrixAt(i, m4);
      const tom = 0.72 + ((x * 7 + z * 13) % 5 + 5) % 5 * 0.09; cor.setRGB(tom, tom * 0.97, tom * 1.1); im.setColorAt(i, cor); });
    im.receiveShadow = true; g.add(im);
  }
  /* teto escuro sobre tudo (a câmera não passa: camFora) */
  semSombra(add(new THREE.BoxGeometry(46, 0.4, 116), pedraNegra([12, 30], new THREE.Color(0.22, 0.21, 0.32)), -2, 7.9, 0));

  /* paredes instanciadas nas bordas da planta (1 desenho + 1 do friso dourado) */
  {
    const segs = [];
    for (const [x1, z1, x2, z2] of RETS) {
      const lados = [
        { de: [x1, z1], ate: [x2, z1], n: [0, -1] }, { de: [x1, z2], ate: [x2, z2], n: [0, 1] },
        { de: [x1, z1], ate: [x1, z2], n: [-1, 0] }, { de: [x2, z1], ate: [x2, z2], n: [1, 0] }];
      for (const L of lados) {
        const comp = Math.hypot(L.ate[0] - L.de[0], L.ate[1] - L.de[1]), passos = Math.max(1, Math.round(comp / 2));
        for (let k = 0; k < passos; k++) {
          const t = (k + 0.5) / passos, mx = L.de[0] + (L.ate[0] - L.de[0]) * t, mz = L.de[1] + (L.ate[1] - L.de[1]) * t;
          if (dentroRet(mx + L.n[0] * 1.3, mz + L.n[1] * 1.3, -0.2)) continue;   // abertura/junção: sem parede
          segs.push({ x: mx + L.n[0] * 0.55, z: mz + L.n[1] * 0.55, ry: L.n[0] === 0 ? 0 : Math.PI / 2 });
        }
      }
    }
    const paredeM = pedraNegra([1, 2], new THREE.Color(0.4, 0.38, 0.52));
    const im = new THREE.InstancedMesh(new THREE.BoxGeometry(2.08, 7.8, 1.15), paredeM, segs.length);
    const friso = new THREE.InstancedMesh(new THREE.BoxGeometry(2.08, 0.22, 1.24), ouroM, segs.length);
    const rodape = new THREE.InstancedMesh(new THREE.BoxGeometry(2.08, 0.9, 1.24), pedraTemplo([1, 0.4], new THREE.Color(0.5, 0.47, 0.58)), segs.length);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s1 = new THREE.Vector3(1, 1, 1);
    segs.forEach((sg, i) => { q.setFromEuler(e.set(0, sg.ry, 0));
      m4.compose(v.set(sg.x, 3.9, sg.z), q, s1); im.setMatrixAt(i, m4);
      m4.compose(v.set(sg.x, 6.1, sg.z), q, s1); friso.setMatrixAt(i, m4);
      m4.compose(v.set(sg.x, 0.45, sg.z), q, s1); rodape.setMatrixAt(i, m4); });
    im.receiveShadow = true; g.add(im); g.add(friso); g.add(rodape);
  }

  /* arcos dos corredores: pilastras + meio-toro de pedra com friso dourado */
  const colM = pedraTemplo([1, 3], new THREE.Color(0.52, 0.5, 0.62)), colBaseM = pedraNegra([1, 1], new THREE.Color(0.44, 0.42, 0.54));
  function arco(x, z, ry, largura = 7) {
    const grp = new THREE.Group(); grp.position.set(x, 0, z); grp.rotation.y = ry; g.add(grp);
    for (const s of [-1, 1]) {
      const pil = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.52, 4.6, 12), colM);
      pil.position.set(s * (largura / 2 - 0.3), 2.3, 0); pil.castShadow = pil.receiveShadow = true; grp.add(pil);
      const cap = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.09, 6, 18).rotateX(Math.PI / 2), ouroM);
      cap.position.set(s * (largura / 2 - 0.3), 4.35, 0); grp.add(cap);
      ob(x + Math.cos(ry) * s * (largura / 2 - 0.3), z - Math.sin(ry) * s * (largura / 2 - 0.3), 0.55);
    }
    const topo = new THREE.Mesh(new THREE.TorusGeometry(largura / 2 - 0.3, 0.34, 8, 24, Math.PI), colBaseM);
    topo.position.y = 4.6; topo.castShadow = true; grp.add(topo);
    const fio = new THREE.Mesh(new THREE.TorusGeometry(largura / 2 - 0.3, 0.07, 6, 24, Math.PI), ouroM);
    fio.position.set(0, 4.6, 0.36); grp.add(fio);
    return grp;
  }
  arco(0, 44, 0, 12); arco(0, 26, 0); arco(0, 19, 0); arco(-6, 14.5, Math.PI / 2);
  arco(-11.5, 6, 0); arco(7.5, -12, 0); arco(7.5, -20, 0); arco(7.5, -28, 0); arco(7.5, -34, 0);

  /* placas de símbolo nas paredes dos corredores (a identidade da marca) */
  const placasParede = [];
  {
    const coresCss = ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff', '#f2c86a'];
    const pontos = [[-3.4, 29, Math.PI / 2], [3.4, 23, -Math.PI / 2], [-3.4, 16.5, Math.PI / 2],
      [-14.9, 5, Math.PI / 2], [-8.1, 2, -Math.PI / 2], [10.9, -16, -Math.PI / 2], [4.1, -24, Math.PI / 2], [10.9, -31, -Math.PI / 2]];
    pontos.forEach(([x, z, ry], i) => {
      const sim = SIMBOLOS[i % 5];
      const mat = new THREE.MeshBasicMaterial({ map: texturaSimbolo(sim, coresCss[i % 5]), toneMapped: false });
      const p = semSombra(add(new THREE.PlaneGeometry(1.9, 1.9), mat, x, 3.1, z, ry)); p.receiveShadow = false;
      placasParede.push({ sim, mat });
    });
  }

  /* sombra de contato falsa dos enfeites (instanciada) */
  const sombrasLista = [];
  const contato = (x, z, r) => sombrasLista.push([x, z, r]);

  /* ---------------- vestíbulo: estelas dos símbolos, placa da marca, saída */
  const estelas = SIMBOLOS.map((sim, i) => {
    const pos = [[-8.5, 38], [-8.5, 44.5], [-8.5, 50], [8.5, 38], [8.5, 50]][i];
    const grp = new THREE.Group(); grp.position.set(pos[0], 0, pos[1]);
    grp.rotation.y = pos[0] < 0 ? Math.PI / 2 : -Math.PI / 2; g.add(grp);
    const base = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.4, 0.7, 10), colBaseM); base.position.y = 0.35; base.castShadow = base.receiveShadow = true; grp.add(base);
    const corpo = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 1.0, 3.6, 4), pedraNegra([1, 2], new THREE.Color(0.4, 0.38, 0.5)));
    corpo.position.y = 2.5; corpo.rotation.y = Math.PI / 4; corpo.castShadow = corpo.receiveShadow = true; grp.add(corpo);
    const topo = new THREE.Mesh(new THREE.ConeGeometry(1.05, 0.9, 4), obsidiana); topo.position.y = 4.75; topo.rotation.y = Math.PI / 4; topo.castShadow = true; grp.add(topo);
    const corCss = ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff', '#f2c86a'][i];
    const placaMat = new THREE.MeshBasicMaterial({ map: texturaSimbolo(sim, corCss), toneMapped: false });
    const placa = new THREE.Mesh(new THREE.PlaneGeometry(1.35, 1.35), placaMat); placa.position.set(0, 2.9, 0.82); grp.add(placa);
    const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: new THREE.Color(corCss), transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    brilho.scale.set(3.6, 3.6, 1); brilho.position.set(0, 2.9, 1.1); grp.add(brilho);
    contato(pos[0], pos[1], 1.7); ob(pos[0], pos[1], 1.15);
    return { sim, placaMat, brilho, aceso: 0 };
  });
  /* placa da marca no chão do vestíbulo: pisar abre as grades */
  const marcaMat = new THREE.MeshBasicMaterial({ map: texturaMarca(), transparent: true, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
  const placaMarca = semSombra(add(new THREE.CircleGeometry(2.1, 40).rotateX(-Math.PI / 2), marcaMat, 0, 0.12, 42));
  placaMarca.receiveShadow = false;
  const anelMarca = semSombra(add(new THREE.RingGeometry(2.15, 2.45, 44).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: 0xf2c86a, transparent: true, opacity: 0.7, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }), 0, 0.11, 42));
  anelMarca.receiveShadow = false;
  /* arco de saída (sul, atrás de quem entra) */
  for (const s of [-1, 1]) { add(new THREE.BoxGeometry(0.65, 4.6, 0.65), colM, s * 2.0, 2.3, 51); ob(s * 2.0, 51, 0.55); }
  add(new THREE.BoxGeometry(4.9, 0.7, 0.8), colBaseM, 0, 4.85, 51);
  const luzSaida = semSombra(add(new THREE.PlaneGeometry(3.5, 4.4),
    new THREE.MeshBasicMaterial({ color: 0xffe9c8, transparent: true, opacity: 0.55, toneMapped: false, side: THREE.DoubleSide, depthWrite: false }), 0, 2.2, 50.85));
  luzSaida.receiveShadow = false;
  const marcaSaida = semSombra(add(new THREE.PlaneGeometry(1.7, 1.7), marcaMat.clone(), 0, 4.85, 50.55));
  marcaSaida.rotation.y = Math.PI; marcaSaida.receiveShadow = false;

  /* ---------------- Porta 1: grades que sobem (vestíbulo → corredor) */
  const grades = new THREE.Group(); grades.position.set(0, 0, 34); g.add(grades);
  {
    for (const s of [-1, 1]) {
      const pil = new THREE.Mesh(new THREE.BoxGeometry(0.9, 6.4, 1.1), colBaseM);
      pil.position.set(s * 3.9, 3.2, 0); pil.castShadow = pil.receiveShadow = true; grades.add(pil); ob(s * 3.9, 34, 0.7);
    }
    const verga = new THREE.Mesh(new THREE.BoxGeometry(8.7, 0.9, 1.1), colBaseM);
    verga.position.y = 6.6; verga.castShadow = true; grades.add(verga);
    const placa = new THREE.Mesh(new THREE.PlaneGeometry(1.8, 1.8), marcaMat.clone());
    placa.position.set(0, 6.6, 0.62); grades.add(placa);
  }
  const barras = new THREE.Group(); grades.add(barras);
  {
    const barraM = new THREE.MeshPhongMaterial({ color: 0x2a2438, specular: 0xc8b8ff, shininess: 80 });
    for (let k = 0; k < 9; k++) {
      const b = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 6.1, 8), barraM);
      b.position.set(-3.2 + k * 0.8, 3.05, 0); b.castShadow = true; barras.add(b);
      const ponta = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.5, 6), ouroM);
      ponta.position.set(-3.2 + k * 0.8, 0.25, 0); ponta.rotation.x = Math.PI; barras.add(ponta);
    }
    for (const y of [1.4, 3.4, 5.4]) {
      const trav = new THREE.Mesh(new THREE.BoxGeometry(7, 0.22, 0.22), barraM);
      trav.position.y = y; barras.add(trav);
    }
  }

  /* ---------------- Porta 2: a porta enorme de pedra negra que sobe */
  const portaNegra = new THREE.Group(); portaNegra.position.set(2.2, 0, -6.5); g.add(portaNegra);
  const folhaNegra = new THREE.Group(); portaNegra.add(folhaNegra);
  {
    for (const s of [-1, 1]) {
      const pil = new THREE.Mesh(new THREE.BoxGeometry(1.4, 7.8, 1.4), colBaseM);
      pil.position.set(-1.6, 3.9, s * 4.3); pil.castShadow = pil.receiveShadow = true; portaNegra.add(pil); ob(0.6, -6.5 + s * 4.3, 0.85);
      const cap = new THREE.Mesh(new THREE.TorusGeometry(0.85, 0.1, 6, 20).rotateX(Math.PI / 2), ouroM);
      cap.position.set(-1.6, 6.9, s * 4.3); portaNegra.add(cap);
    }
    const verga = new THREE.Mesh(new THREE.BoxGeometry(1.7, 1.3, 10.2), colBaseM);
    verga.position.set(-1.2, 7.15, 0); verga.castShadow = true; portaNegra.add(verga);
    const inscricao = new THREE.Mesh(new THREE.PlaneGeometry(9.4, 1.18),
      new THREE.MeshBasicMaterial({ map: texturaInscricao(), toneMapped: false }));
    inscricao.position.set(-2.12, 7.15, 0); inscricao.rotation.y = -Math.PI / 2; portaNegra.add(inscricao);
    const folhaM = pedraNegra([2, 3], new THREE.Color(0.3, 0.29, 0.4));
    const folha = new THREE.Mesh(new THREE.BoxGeometry(1.7, 7.6, 7.6), folhaM);
    folha.position.y = 3.8; folha.castShadow = folha.receiveShadow = true; folhaNegra.add(folha);
    for (const py of [1.9, 4.1, 6.3]) for (const pz of [-1.95, 1.95]) {
      const mold = new THREE.Mesh(new THREE.BoxGeometry(0.1, 1.85, 3.3), ouroM);
      mold.position.set(-0.88, py, pz); folhaNegra.add(mold);
      const dentro = new THREE.Mesh(new THREE.BoxGeometry(0.12, 1.65, 3.1), obsidiana);
      dentro.position.set(-0.9, py, pz); folhaNegra.add(dentro);
    }
    const marca = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 4.6), marcaMat.clone());
    marca.position.set(-1.02, 4.3, 0); marca.rotation.y = -Math.PI / 2; folhaNegra.add(marca);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xf2c86a, transparent: true, opacity: 0.45, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    halo.scale.set(8, 8, 1); halo.position.set(-1.6, 4.3, 0); folhaNegra.add(halo);
    portaNegra.userData.halo = halo;
  }

  /* ---------------- braseiros (corredor do guardião + câmara do chefe) */
  function braseiro(x, z, corChama = 0xffc878, faixa = null) {
    const grp = new THREE.Group(); grp.position.set(x, 0, z); g.add(grp);
    const pe = new THREE.Mesh(new THREE.LatheGeometry([[0.6, 0], [0.32, 0.2], [0.24, 1.2], [0.34, 1.5], [0.78, 1.8], [0.86, 2.0], [0.64, 2.1]].map(([px, py]) => new THREE.Vector2(px, py)), 14), colBaseM);
    pe.castShadow = pe.receiveShadow = true; grp.add(pe);
    const brasa = new THREE.Mesh(new THREE.CircleGeometry(0.62, 16).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: 0xff8a3a, toneMapped: false })); brasa.position.y = 2.06; grp.add(brasa);
    const chama = new THREE.Sprite(new THREE.SpriteMaterial({ map: chamaTex, color: corChama, transparent: true, opacity: 0.95, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    chama.scale.set(1.4, 2.3, 1); chama.position.y = 3.15; grp.add(chama);
    const luzChao = new THREE.Mesh(new THREE.CircleGeometry(3.8, 24).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ map: brilhoTex, color: 0xffa050, transparent: true, opacity: 0.32, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    luzChao.position.y = 0.1; grp.add(luzChao);
    contato(x, z, 1.25); ob(x, z, 0.85, faixa);
    return { grp, chama, brasa, luzChao, nivel: 1, alvo: 1, x, z };
  }
  const braseirosCorr = [braseiro(10.1, -8), braseiro(10.1, -16), braseiro(10.1, -24), braseiro(10.1, -31)];
  const braseirosChefe = [braseiro(-12.3, -50.3), braseiro(12.3, -50.3), braseiro(-12.3, -36), braseiro(12.3, -36)];

  /* ---------------- câmara do chefe: medalhão, porta negra ao fundo, sol negro, Erya, baú */
  const medalhao = semSombra(add(new THREE.CircleGeometry(10.5, 48).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: texturaMedalhao(), transparent: true, opacity: 0.92, depthWrite: false, toneMapped: false }), 0, 0.13, -43));
  medalhao.receiveShadow = false;
  const aneis = [5.2, 8.2].map((r, i) => semSombra(add(new THREE.RingGeometry(r - 0.14, r + 0.14, 56).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: i ? 0xb070ff : 0xf2c86a, transparent: true, opacity: 0.4, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }), 0, 0.14 + i * 0.005, -43)));
  aneis.forEach(a => { a.receiveShadow = false; });
  {
    /* a porta de pedra negra do fundo, fechada, com a inscrição e a marca */
    const fundo = new THREE.Group(); fundo.position.set(0, 0, -51.4); g.add(fundo);
    for (const s of [-1, 1]) {
      const pil = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 1.0, 7.4, 14), colM);
      pil.position.set(s * 5.6, 3.7, 0.4); pil.castShadow = pil.receiveShadow = true; fundo.add(pil); ob(s * 5.6, -51, 1.0);
      const cap = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.1, 6, 20).rotateX(Math.PI / 2), ouroM);
      cap.position.set(s * 5.6, 6.6, 0.4); fundo.add(cap);
    }
    const folhaM = pedraNegra([2, 3], new THREE.Color(0.3, 0.29, 0.4));
    for (const s of [-1, 1]) {
      const folha = new THREE.Mesh(new THREE.BoxGeometry(4.9, 7.4, 0.9), folhaM);
      folha.position.set(s * 2.5, 3.7, 0); folha.castShadow = folha.receiveShadow = true; fundo.add(folha);
      for (const py of [1.9, 4.3]) {
        const mold = new THREE.Mesh(new THREE.BoxGeometry(3.7, 1.95, 0.1), ouroM);
        mold.position.set(s * 2.5, py, 0.5); fundo.add(mold);
        const dentro = new THREE.Mesh(new THREE.BoxGeometry(3.5, 1.75, 0.12), obsidiana);
        dentro.position.set(s * 2.5, py, 0.52); fundo.add(dentro);
      }
      const arg = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.08, 8, 24), ouroM);
      arg.position.set(s * 0.8, 3.4, 0.75); fundo.add(arg);
    }
    const verga = new THREE.Mesh(new THREE.BoxGeometry(13.4, 1.25, 1.3), colBaseM);
    verga.position.set(0, 7.0, 0.2); fundo.add(verga);
    const inscricao = new THREE.Mesh(new THREE.PlaneGeometry(12.6, 1.05),
      new THREE.MeshBasicMaterial({ map: texturaInscricao(), toneMapped: false }));
    inscricao.position.set(0, 7.0, 0.9); fundo.add(inscricao);
    const marca = new THREE.Mesh(new THREE.PlaneGeometry(4.4, 4.4), marcaMat.clone());
    marca.position.set(0, 5.1, 0.72); fundo.add(marca);
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xf2c86a, transparent: true, opacity: 0.45, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    halo.scale.set(8.5, 8.5, 1); halo.position.set(0, 5.1, 1.1); fundo.add(halo);
  }
  const solNegro = new THREE.Group(); solNegro.position.set(0, 6.1, -50.6); g.add(solNegro);
  {
    const disco = new THREE.Mesh(new THREE.CircleGeometry(1.55, 40), new THREE.MeshBasicMaterial({ color: 0x030208, toneMapped: false }));
    solNegro.add(disco);
    const coroaSol = new THREE.Mesh(new THREE.RingGeometry(1.55, 1.95, 48),
      new THREE.MeshBasicMaterial({ color: 0x8a5aff, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
    solNegro.add(coroaSol); solNegro.userData.coroa = coroaSol;
    const haloSol = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0x6a3aff, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    haloSol.scale.set(8, 8, 1); haloSol.position.z = -0.4; solNegro.add(haloSol);
    const raios = new THREE.Group(); solNegro.add(raios); solNegro.userData.raios = raios;
    for (let k = 0; k < 12; k++) { const a = k / 12 * TAU;
      const raio = new THREE.Mesh(new THREE.ConeGeometry(0.14, 1.0 + (k % 3) * 0.35, 5),
        new THREE.MeshBasicMaterial({ color: 0x4a2a9a, transparent: true, opacity: 0.8, toneMapped: false }));
      raio.position.set(Math.cos(a) * 2.35, Math.sin(a) * 2.35, -0.15); raio.rotation.z = a - Math.PI / 2; raios.add(raio); }
  }
  /* Erya: presença luminosa distante, nunca combatente */
  const erya = new THREE.Group(); erya.position.set(10.8, 0, -46); g.add(erya); ob(10.8, -46, 0.8);
  const eryaNucleo = new THREE.Mesh(new THREE.SphereGeometry(0.34, 18, 14),
    new THREE.MeshBasicMaterial({ color: 0xfff3d0, toneMapped: false })); eryaNucleo.position.y = 1.35; erya.add(eryaNucleo);
  const eryaHalo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xffe9a0, transparent: true, opacity: 0.85, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  eryaHalo.scale.set(3.6, 4.6, 1); eryaHalo.position.y = 1.5; erya.add(eryaHalo);
  const eryaChao = new THREE.Mesh(new THREE.CircleGeometry(2.6, 26).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ map: brilhoTex, color: 0xffe9a0, transparent: true, opacity: 0.5, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  eryaChao.position.y = 0.1; erya.add(eryaChao);
  /* baú da faixa: aparece quando a câmara do chefe limpa */
  const bau = new THREE.Group(); bau.position.set(0, 0, -48.6); bau.visible = false; g.add(bau); ob(0, -48.6, 1.1);
  {
    const corpo = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.95, 1.25), pedraNegra([1, 1], new THREE.Color(0.36, 0.34, 0.46)));
    corpo.position.y = 0.48; corpo.castShadow = corpo.receiveShadow = true; bau.add(corpo);
    const tampa = new THREE.Mesh(new THREE.CylinderGeometry(0.64, 0.64, 1.9, 14, 1, false, 0, Math.PI).rotateZ(Math.PI / 2).rotateY(Math.PI / 2), obsidiana);
    tampa.position.y = 0.95; tampa.castShadow = true; bau.add(tampa);
    for (const px of [-0.7, 0, 0.7]) {
      const cinta = new THREE.Mesh(new THREE.BoxGeometry(0.18, 1.05, 1.32), ouroM);
      cinta.position.set(px, 0.52, 0); bau.add(cinta);
    }
    const gema = new THREE.Mesh(new THREE.OctahedronGeometry(0.2), new THREE.MeshBasicMaterial({ color: 0xf2c86a, toneMapped: false }));
    gema.position.set(0, 1.05, 0.68); bau.add(gema); bau.userData.gema = gema;
    const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xf2c86a, transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    halo.scale.set(4.2, 4.2, 1); halo.position.y = 1.1; bau.add(halo);
    contato(0, -48.6, 1.6);
  }

  /* ---------------- câmara do objetivo: um cenário por faixa, visível só na dela */
  const CAM = { x: -9, z: -8 };
  const CANTOS = [[-15, -13], [-3, -13], [-15, -3], [-3, -3]];
  function placaChao(x, z, sim, corCss, raio = 1.45) {
    const grp = new THREE.Group(); grp.position.set(x, 0, z); g.add(grp);
    const disco = new THREE.Mesh(new THREE.CylinderGeometry(raio, raio + 0.15, 0.16, 26), colBaseM);
    disco.position.y = 0.08; disco.receiveShadow = true; grp.add(disco);
    const anelM = new THREE.MeshBasicMaterial({ color: new THREE.Color(corCss), transparent: true, opacity: 0.35, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
    const anel = new THREE.Mesh(new THREE.RingGeometry(raio - 0.18, raio, 30).rotateX(-Math.PI / 2), anelM);
    anel.position.y = 0.18; grp.add(anel);
    let placaMat = null;
    if (sim) {
      placaMat = new THREE.MeshBasicMaterial({ map: texturaSimbolo(sim, corCss), transparent: true, opacity: 0.92, depthWrite: false, toneMapped: false });
      const placa = new THREE.Mesh(new THREE.CircleGeometry(raio - 0.32, 26).rotateX(-Math.PI / 2), placaMat);
      placa.position.y = 0.17; grp.add(placa);
    }
    const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: new THREE.Color(corCss), transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
    brilho.scale.set(3.4, 3.4, 1); brilho.position.y = 0.9; grp.add(brilho);
    return { grp, x, z, sim, anelM, placaMat, brilho, armada: true, acesa: 0 };
  }
  const objGrupos = [];
  const objPecas = [];
  { /* 0 Túneis: 4 placas de símbolos */
    const pecas = CANTOS.map(([x, z], i) => placaChao(x, z, ['luz', 'sombra', 'memoria', 'vazio'][i], ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff'][i]));
    objPecas.push({ placas: pecas }); objGrupos.push(pecas.map(p => p.grp));
  }
  { /* 1 Luz: braseiro-fonte no centro + 4 braseiros apagados */
    const fonte = braseiro(CAM.x, CAM.z, 0xffe9a0, 1);
    const alvos = CANTOS.map(([x, z]) => { const b = braseiro(x, z, 0xffe9a0, 1); b.nivel = 0; b.alvo = 0; return b; });
    objPecas.push({ fonte, alvos }); objGrupos.push([fonte.grp, ...alvos.map(b => b.grp)]);
  }
  { /* 2 Sombra: 4 sinos pendurados, placa embaixo de cada um */
    const sinos = [-15, -11, -7, -3].map(x => {
      const grp = new THREE.Group(); grp.position.set(x, 0, -13.5); g.add(grp);
      for (const s of [-1, 1]) { const pil = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.2, 4.4, 8), colM);
        pil.position.set(s * 1.1, 2.2, 0); pil.castShadow = true; grp.add(pil); }
      const viga = new THREE.Mesh(new THREE.BoxGeometry(2.7, 0.24, 0.3), colBaseM); viga.position.y = 4.45; grp.add(viga);
      const sino = new THREE.Group(); sino.position.y = 4.35; grp.add(sino);
      const corpoS = new THREE.Mesh(new THREE.LatheGeometry([[0.06, 0], [0.42, -0.25], [0.5, -0.85], [0.72, -1.25], [0.78, -1.45]].map(([px, py]) => new THREE.Vector2(px, py)), 18),
        new THREE.MeshPhongMaterial({ color: 0x8a7aff, specular: 0xe0d8ff, shininess: 70, emissive: 0x1c1440 }));
      corpoS.castShadow = true; sino.add(corpoS);
      const badalo = new THREE.Mesh(new THREE.SphereGeometry(0.17, 10, 8), ouroM); badalo.position.y = -1.5; sino.add(badalo);
      const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xa894ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
      brilho.scale.set(3.6, 3.6, 1); brilho.position.y = 3.4; grp.add(brilho);
      const placa = placaChao(x, -11.6, 'sombra', '#a894ff', 1.3);
      ob(x - 1.1, -13.5, 0.35, 2); ob(x + 1.1, -13.5, 0.35, 2); contato(x, -13.5, 1.3);
      return { grp, sino, brilho, placa, x, z: -11.6, armada: true, acesa: 0, balanco: 0 };
    });
    objPecas.push({ sinos }); objGrupos.push(sinos.flatMap(s => [s.grp, s.placa.grp]));
  }
  { /* 3 Memória: 5 placas de símbolos em círculo */
    const pecas = SIMBOLOS.map((sim, i) => { const a = -Math.PI / 2 + i / 5 * TAU;
      return placaChao(CAM.x + Math.cos(a) * 5.6, CAM.z + Math.sin(a) * 5.6, sim, ['#ffe9a0', '#a894ff', '#7ad8e8', '#c890ff', '#f2c86a'][i], 1.35); });
    objPecas.push({ placas: pecas }); objGrupos.push(pecas.map(p => p.grp));
  }
  { /* 4 Vazio: 4 pilares com tempo + chão marcado que fere */
    const pilares = CANTOS.map(([x, z]) => {
      const grp = new THREE.Group(); grp.position.set(x, 0, z); g.add(grp);
      const base = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 1.05, 0.6, 10), colBaseM); base.position.y = 0.3; base.castShadow = base.receiveShadow = true; grp.add(base);
      const fuste = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.62, 3.1, 12), pedraNegra([1, 2], new THREE.Color(0.38, 0.36, 0.5)));
      fuste.position.y = 2.15; fuste.castShadow = true; grp.add(fuste);
      const orbeM = new THREE.MeshBasicMaterial({ color: 0x2a1a4a, toneMapped: false });
      const orbe = new THREE.Mesh(new THREE.OctahedronGeometry(0.42), orbeM); orbe.position.y = 4.15; grp.add(orbe);
      const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xb070ff, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
      brilho.scale.set(3.8, 3.8, 1); brilho.position.y = 4.15; grp.add(brilho);
      const anelM = new THREE.MeshBasicMaterial({ color: 0xb070ff, transparent: true, opacity: 0.3, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
      const anel = new THREE.Mesh(new THREE.RingGeometry(1.25, 1.5, 30).rotateX(-Math.PI / 2), anelM); anel.position.y = 0.14; grp.add(anel);
      ob(x, z, 0.95, 4); contato(x, z, 1.4);
      return { grp, x, z, orbe, orbeM, brilho, anelM, armada: true, acesaAte: 0 };
    });
    const armadilhas = [[-9, -12.5], [-13.5, -8], [-4.5, -8], [-9, -3.5], [-9, -8]].map(([x, z]) => {
      const m = new THREE.MeshBasicMaterial({ color: 0xb070ff, transparent: true, opacity: 0.22, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
      const disco = new THREE.Mesh(new THREE.CircleGeometry(1.55, 26).rotateX(-Math.PI / 2), m);
      disco.position.set(x, 0.13, z); g.add(disco);
      const anelM = new THREE.MeshBasicMaterial({ color: 0xd8a8ff, transparent: true, opacity: 0.55, depthWrite: false, toneMapped: false, side: THREE.DoubleSide });
      const anel = new THREE.Mesh(new THREE.RingGeometry(1.4, 1.58, 28).rotateX(-Math.PI / 2), anelM);
      anel.position.set(x, 0.14, z); g.add(anel);
      return { grp: disco, anel, x, z, m, anelM };
    });
    objPecas.push({ pilares, armadilhas }); objGrupos.push([...pilares.map(p => p.grp), ...armadilhas.flatMap(a => [a.grp, a.anel])]);
  }
  { /* 5 Escolha: placa dourada (preço) e placa violeta (luta), duas portinhas ao fundo */
    const dourada = placaChao(-13, -8, 'escolha', '#f2c86a', 1.9);
    const violeta = placaChao(-5, -8, 'vazio', '#c890ff', 1.9);
    const portas = [[-13, 0xf2c86a], [-5, 0xb070ff]].map(([x, cor]) => {
      const grp = new THREE.Group(); grp.position.set(x, 0, -15.4); g.add(grp);
      const folha = new THREE.Mesh(new THREE.BoxGeometry(3.4, 5.6, 0.6), pedraNegra([1, 2], new THREE.Color(0.32, 0.3, 0.42)));
      folha.position.y = 2.8; folha.castShadow = folha.receiveShadow = true; grp.add(folha);
      const mold = new THREE.Mesh(new THREE.BoxGeometry(3.7, 5.9, 0.3), new THREE.MeshPhongMaterial({ color: cor, emissive: new THREE.Color(cor).multiplyScalar(0.25), shininess: 60 }));
      mold.position.set(0, 2.8, -0.18); grp.add(mold);
      const brilho = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: cor, transparent: true, opacity: 0.4, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
      brilho.scale.set(5, 6, 1); brilho.position.set(0, 2.9, 0.7); grp.add(brilho);
      return grp;
    });
    objPecas.push({ dourada, violeta }); objGrupos.push([dourada.grp, violeta.grp, ...portas]);
  }
  objGrupos.forEach(lista => lista.forEach(o => { o.visible = false; }));

  /* sombras de contato instanciadas de todos os enfeites */
  {
    const im = new THREE.InstancedMesh(new THREE.CircleGeometry(1, 22).rotateX(-Math.PI / 2),
      new THREE.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.42, depthWrite: false }), sombrasLista.length);
    const m4 = new THREE.Matrix4();
    sombrasLista.forEach(([x, z, r], i) => { m4.makeScale(r, 1, r); m4.setPosition(x, 0.1, z); im.setMatrixAt(i, m4); });
    g.add(im);
  }

  /* luzes: 1 hemisfério + 3 pontos (um segue o jogador: corredor nunca fica preto) */
  const hemi = new THREE.HemisphereLight(0xcfc0a8, 0x2a2018, 0.95); g.add(hemi);
  const luzJogador = new THREE.PointLight(0xffc878, 1.15, 30, 1.5); luzJogador.position.set(0, 4.6, 44); g.add(luzJogador);
  const luzCamara = new THREE.PointLight(0xffc878, 1.0, 34, 1.4); luzCamara.position.set(CAM.x, 5.6, CAM.z); g.add(luzCamara);
  const luzChefe = new THREE.PointLight(0xb070ff, 1.25, 44, 1.4); luzChefe.position.set(0, 6, -43); g.add(luzChefe);
  const luzErya = new THREE.PointLight(0xffe9a0, 0.8, 16, 1.6); luzErya.position.set(10.8, 2.2, -46); g.add(luzErya);

  /* poeira/luz flutuando (um Points só, espalhado pela planta) */
  const NPOEIRA = (typeof TOUCH !== 'undefined' && TOUCH) ? 200 : 340;
  const poeiraPos = new Float32Array(NPOEIRA * 3);
  for (let i = 0; i < NPOEIRA; i++) {
    let x = 0, z = 0, tent = 0;
    do { x = -18 + Math.random() * 32; z = -52 + Math.random() * 104; } while (!dentroRet(x, z, 0.5) && ++tent < 20);
    poeiraPos[i * 3] = x; poeiraPos[i * 3 + 1] = 0.4 + Math.random() * 6; poeiraPos[i * 3 + 2] = z;
  }
  const poeiraGeo = new THREE.BufferGeometry(); poeiraGeo.setAttribute('position', new THREE.BufferAttribute(poeiraPos, 3));
  const poeira = new THREE.Points(poeiraGeo, new THREE.PointsMaterial({ map: brilhoTex, color: 0xffe2b0, size: 0.2, transparent: true, opacity: 0.5, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }));
  g.add(poeira);
  /* halo de luz carregada (faixa Luz): segue o jogador */
  const haloJogador = new THREE.Sprite(new THREE.SpriteMaterial({ map: brilhoTex, color: 0xffe9a0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false, toneMapped: false }));
  haloJogador.scale.set(4.6, 4.6, 1); haloJogador.visible = false; scene.add(haloJogador);

  /* aviso no chão do golpe antecipado do Thornox (círculo que enche) */
  const avisoGrp = new THREE.Group(); avisoGrp.visible = false; scene.add(avisoGrp);
  const avisoFundo = new THREE.Mesh(new THREE.CircleGeometry(5, 40).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: 0xb070ff, transparent: true, opacity: 0.2, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  const avisoCheio = new THREE.Mesh(new THREE.CircleGeometry(5, 40).rotateX(-Math.PI / 2),
    new THREE.MeshBasicMaterial({ color: 0xd8a8ff, transparent: true, opacity: 0.45, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
  avisoFundo.position.y = 0.16; avisoCheio.position.y = 0.18; avisoGrp.add(avisoFundo); avisoGrp.add(avisoCheio);

  // ---------------- a corrida
  // HUD pequena na coluna da direita, abaixo do minimapa: 2 linhas, sem
  // banner no meio da tela (atrapalhava o auto attack). Esconde o #quest
  // só aqui dentro.
  const hudCss = document.createElement('style');
  hudCss.textContent = `.qm-hud{position:fixed;right:calc(8px + env(safe-area-inset-right));top:196px;width:158px;box-sizing:border-box;z-index:60;background:rgba(14,10,22,.82);border:1px solid #f2c86a;border-radius:10px;padding:5px 8px;color:#fff3d0;font:700 11px/1.35 'Nunito',sans-serif;pointer-events:none}
  body.touch .qm-hud{top:150px;width:150px}
  @media (max-height:420px){.qm-hud{font-size:10px}body.touch .qm-hud{top:116px}}
  .qm-hud.hidden{display:none}.qm-hud .qm-obj{opacity:.92;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .qm-hud b.pouco{color:#ff7070}
  body.qm-dentro #quest{display:none!important}`;
  document.head.appendChild(hudCss);
  const hud = document.createElement('div'); hud.className = 'qm-hud hidden'; document.body.appendChild(hud);
  let hudTxt = '';
  let run = null, leaveT = 0, armada = false, camDistAntes = null;
  const dentro = () => Math.abs(P.z - M.z) < C.r + 6 && Math.abs(P.x - M.x) < C.r + 6;
  const local = () => [P.x - M.x, P.z - M.z];
  const meus = () => mobs.filter(m => m.qm);
  const vivos = () => meus().filter(m => !m.dead && !m.d.objeto);
  const cristaisVivos = () => meus().filter(m => !m.dead && m.qmPapel === 'cristal');
  const chefeVivo = () => vivos().find(m => m.qmPapel === 'chefe');
  const embaralha = a => { const b = [...a]; for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
  const sequencia = (n, max) => Array.from({ length: n }, () => Math.floor(Math.random() * max));

  function aplicarTema(idx) {
    temaAtual = idx; const F = FAIXAS[idx];
    hemi.color.setHex(F.hemi[0]); hemi.groundColor.setHex(F.hemi[1]); hemi.intensity = F.hemi[2];
    luzJogador.color.setHex(F.luz); luzJogador.intensity = idx === 4 ? 0.95 : 1.15;
    luzCamara.color.setHex(F.luz); luzCamara.intensity = idx === 4 ? 0.55 : 1.0;
    luzChefe.color.setHex(idx >= 4 ? 0xb070ff : F.luz); luzChefe.intensity = idx >= 4 ? 1.45 : 1.1;
    aneis.forEach((a, i) => { a.material.color.setHex(i === 1 ? F.cor : 0xf2c86a); });
    poeira.material.color.setHex(F.cor);
    estelas.forEach(e => { e.aceso = (F.sim === 'tunel' || e.sim === F.sim || SIMBOLOS.indexOf(e.sim) < idx - 1) ? 1 : 0.16; });
    placasParede.forEach(p => { p.mat.color.setScalar(F.sim === 'tunel' || p.sim === F.sim ? 1 : 0.45); });
    braseirosCorr.forEach(b => { b.alvo = F.tochas >= 1 ? 1 : F.tochas <= 0 ? 0 : 0.55; });
    braseirosChefe.forEach(b => { b.alvo = idx === 4 ? 0.25 : 1; });
    solNegro.visible = idx >= 4;
    objGrupos.forEach((lista, i) => lista.forEach(o => { o.visible = i === idx; }));
    hud.style.borderColor = F.css;
  }
  function fogDaSala() {
    if (!scene.fog || temaAtual < 0) return;
    scene.fog.color.setHex(FAIXAS[temaAtual].fog); scene.fog.near = 13; scene.fog.far = 68;
  }
  function fogNormal() {
    if (!scene.fog) return;
    const touch = typeof TOUCH !== 'undefined' && TOUCH;
    scene.fog.near = touch ? 32 : 38; scene.fog.far = touch ? 125 : 165;
  }
  function limpar() {
    for (const m of meus()) { m.dead = true; scene.remove(m.model.g); if (m.model.qmDispose) m.model.qmDispose(); if (m.lab) m.lab.remove(); }
    mobs = mobs.filter(m => !m.qm);
    avisoGrp.visible = false; haloJogador.visible = false;
  }
  function mostrarHud(sim) {
    hud.classList.toggle('hidden', !sim);
    if (document.body.classList) document.body.classList.toggle('qm-dentro', !!sim);
    if (!sim) hudTxt = '';
  }
  function dar(it, n, lista) {
    if (!ITEMS[it] || n <= 0) return;
    P.inv[it] = (P.inv[it] || 0) + n;
    lista.push(`${typeof icoTxt === 'function' ? icoTxt(it) : ITEMS[it].ic} ${ITEMS[it].name}${n > 1 ? ' ×' + n : ''}`);
  }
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
  function criar(tipo, lx, lz, papel) {
    const F = FAIXAS[run.f], L = run.mobLv, E = escala(L);
    const m = spawnMob(tipo, null, { x: M.x + lx, z: M.z + lz });
    const mini = papel === 'mini' || papel === 'guardiao', chefe = papel === 'chefe', cristal = papel === 'cristal';
    const hp = cristal ? Math.round(E.hp * 2.2) : Math.round(E.hp * (chefe ? 16 : mini ? 11 : 1) * (0.9 + Math.random() * 0.2));
    const drops = cristal ? [] : [['red_g', 0.16], ['blue_m', 0.16], ['fragmento_dourado', 0.008 + run.f * 0.004]].filter(([id]) => ITEMS[id]);
    m.d = { ...m.d, lv: L + (chefe ? 5 : mini ? 3 : 0), hp, atk: Math.round(E.atk * (chefe ? 1.45 : mini ? 1.3 : 1)),
      def: Math.round(E.def * (chefe ? 1.25 : mini ? 1.15 : 1)),
      xp: Math.round((typeof xpNeed === 'function' ? xpNeed(Math.min(299, L)) : 1000) * (chefe ? 0.9 : mini ? 0.3 : 0.013)),
      zeny: cristal ? [0, 0] : [Math.round(E.zeny * (mini || chefe ? 6 : 0.7)), Math.round(E.zeny * (mini || chefe ? 9 : 1.3))],
      aggro: cristal ? 0 : mini || chefe ? 18 : 15, respawn: 1e9, drops };
    Object.defineProperty(m.d, 'semPen', { get: () => (typeof P !== 'undefined' && P.lv || 1) <= F.max + 5, enumerable: true, configurable: true });
    m.hp = m.maxHp = hp; m.noRespawn = true; m.towerFloor = C.zona; m.qm = true; m.qmPapel = papel; m.dg = C.zona;
    m.face = Math.atan2(P.x - m.x, P.z - m.z);
    const sp = m.lab && m.lab.querySelector('span');
    if (sp) sp.innerHTML = cristal ? `💠 ${m.d.name}` : `${m.d.name} <small>Nv ${m.d.lv}</small>`;
    burst(new THREE.Vector3(m.x, 1.2, m.z), F.cor, chefe ? 70 : 16, chefe ? 8 : 4, 0.9);
    return m;
  }
  const tipoDaFaixa = k => FAIXAS[run.f].tipos[k % FAIXAS[run.f].tipos.length][0];
  function grupo(pontos, papel = 'onda') {
    return pontos.map(([lx, lz], k) => criar(tipoDaFaixa(k + (run.semente || 0)), lx, lz, papel));
  }
  function danoJogador(frac, msg) {
    if (P.dead || (P.protT && time < P.protT)) return;
    const dmg = Math.max(1, Math.round((typeof stats !== 'undefined' ? stats.maxHp() : P.maxHp || 100) * frac));
    P.hp -= dmg; P.hurtT = 0.2; P.sit = false;
    if (typeof floater === 'function') floater(P.x, P.y + 2, P.z, dmg, 'hurt');
    Audio8.sfx('ouch'); if (typeof hurtFlash === 'function') hurtFlash(frac); if (typeof breakCast === 'function') breakCast();
    if (msg) log(msg, 'bad');
    if (P.hp <= 0) { P.hp = 0; P.dead = true; P.deadT = typeof Res !== 'undefined' ? Res.espera() : 3; P.combo = 0; onDeath(); }
  }

  // ---------------- objetivo da câmara, um por faixa
  function novoObjetivo() {
    const o = { feito: false, erros: 0 };
    if (run.f === 0) { o.ordem = embaralha([0, 1, 2, 3]); o.prox = 0; }
    if (run.f === 1) { o.acesos = [false, false, false, false]; o.luzAte = 0; }
    if (run.f === 2) { o.seq = sequencia(4, 4); o.prox = 0; o.mostrandoAte = time + 0.6 + o.seq.length * 0.85; }
    if (run.f === 3) { o.seq = sequencia(5, 5); o.prox = 0; o.mostrandoAte = time + 0.6 + o.seq.length * 0.85; }
    if (run.f === 4) { o.acesoAte = [0, 0, 0, 0]; o.danoAte = 0; }
    if (run.f === 5) { o.escolha = null; }
    return o;
  }
  function erroObjetivo(msg) {
    const o = run.obj; o.erros++;
    Audio8.sfx('miss'); log(msg, 'bad');
    if (o.erros <= 3) grupo([[-16, -8], [-2, -8]], 'erro');   // errar chama quem mora aqui
  }
  function concluirObjetivo(msg) {
    if (!run || run.obj.feito) return;
    run.obj.feito = true; run.etapa = 'corr2';
    porta2.abrir = true;
    Audio8.sfx('level');
    log(`✴️ ${msg} A <b>porta de pedra negra</b> está subindo: o corredor do guardião abriu.`, 'gold');
    burst(new THREE.Vector3(M.x + 1, 3, M.z - 6.5), FAIXAS[run.f].cor, 50, 7, 1.1);
  }
  /* pisar: só conta uma vez por entrada na placa (tem que sair e voltar) */
  function pisou(peca, raio = 1.6) {
    const [lx, lz] = local(), d = Math.hypot(lx - peca.x, lz - peca.z);
    if (d > raio + 0.7) { peca.armada = true; return false; }
    if (d < raio && peca.armada) { peca.armada = false; return true; }
    return false;
  }
  function tickObjetivo(dt) {
    const o = run.obj, F = FAIXAS[run.f];
    if (o.feito) return;
    if (run.f === 0) {
      const pecas = objPecas[0].placas;
      pecas.forEach((p, i) => {
        p.acesa = o.ordem.slice(0, o.prox).includes(i) ? 1 : 0;
        if (!pisou(p)) return;
        if (o.ordem[o.prox] === i) { o.prox++; Audio8.sfx('coin');
          log(`✴️ ${SIM_ICONE[p.sim]} certo (${o.prox} de 4).`, 'sys');
          if (o.prox >= 4) concluirObjetivo('As placas lembraram a ordem dos símbolos.');
        } else { o.prox = 0; erroObjetivo('✴️ Ordem errada: as placas apagaram e os túneis acordaram. A ordem está no objetivo, no canto da tela.'); }
      });
    } else if (run.f === 1) {
      const { fonte, alvos } = objPecas[1];
      const [lx, lz] = local();
      if (Math.hypot(lx - fonte.x, lz - fonte.z) < 2.1 && o.luzAte < time + 11) {
        if (o.luzAte <= time) log('☀️ Você pegou a luz. Leve aos braseiros apagados antes de ela apagar!', 'sys');
        o.luzAte = time + 12; Audio8.sfx('buff');
      }
      alvos.forEach((b, i) => {
        b.alvo = o.acesos[i] ? 1 : 0;
        if (!o.acesos[i] && o.luzAte > time && Math.hypot(lx - b.x, lz - b.z) < 2.1) {
          o.acesos[i] = true; Audio8.sfx('coin');
          const n = o.acesos.filter(Boolean).length;
          log(`☀️ Braseiro aceso (${n} de 4).`, 'sys');
          if (n === 2) grupo([[-9, -14.5], [-16, -8]], 'erro');
          if (n >= 4) concluirObjetivo('A câmara inteira acendeu.');
        }
      });
    } else if (run.f === 2 || run.f === 3) {
      const pecas = run.f === 2 ? objPecas[2].sinos : objPecas[3].placas;
      const mostrando = time < o.mostrandoAte;
      const idxMostra = mostrando ? Math.floor((time - (o.mostrandoAte - o.seq.length * 0.85)) / 0.85) : -1;
      pecas.forEach((p, i) => {
        p.acesa = mostrando ? (o.seq[idxMostra] === i ? 1 : 0) : (o.seq.slice(0, o.prox).includes(i) && o.seq[o.prox - 1] === i ? 0.6 : 0);
        if (run.f === 2 && mostrando && o.seq[idxMostra] === i && o.ultimoSino !== idxMostra) {
          o.ultimoSino = idxMostra; p.balanco = 1; Audio8.sfx('coin');
        }
        const alvo = run.f === 2 ? p.placa : p;
        if (mostrando || !pisou(alvo)) return;
        if (run.f === 2) p.balanco = 1;
        if (o.seq[o.prox] === i) { o.prox++; Audio8.sfx('coin');
          if (o.prox >= o.seq.length) concluirObjetivo(run.f === 2 ? 'Os sinos reconheceram o eco.' : 'A memória se lembrou de você.');
        } else { o.prox = 0; o.mostrandoAte = time + 0.8 + o.seq.length * 0.85; o.ultimoSino = -1;
          erroObjetivo(run.f === 2 ? '🌙 Eco errado: os sinos vão tocar de novo. Ouça e repita.' : '🌀 Sequência errada: as placas vão mostrar de novo.'); }
      });
    } else if (run.f === 4) {
      const { pilares, armadilhas } = objPecas[4];
      pilares.forEach((p, i) => {
        if (pisou(p, 1.9)) { o.acesoAte[i] = time + 22; Audio8.sfx('buff');
          log(`⬛ Pilar aceso (${o.acesoAte.filter(t => t > time).length} de 4 acesos). Eles apagam em 22 s!`, 'sys'); }
      });
      if (o.acesoAte.every(t => t > time)) concluirObjetivo('Os quatro pilares seguraram a luz ao mesmo tempo.');
      const [lx, lz] = local();
      if (time > o.danoAte) for (const a of armadilhas) {
        if (Math.hypot(lx - a.x, lz - a.z) < 1.45) { o.danoAte = time + 1.4;
          danoJogador(0.07, '⬛ O chão marcado do Vazio mordeu. Pise fora dos círculos violetas!'); break; }
      }
    } else if (run.f === 5) {
      const { dourada, violeta } = objPecas[5];
      if (!o.escolha && pisou(dourada, 2.0)) {
        o.escolha = 'preco';
        const custo = Math.max(200, Math.round(P.zeny * 0.08));
        if (P.zeny >= custo) { P.zeny -= custo;
          log(`✴️ A marca cobrou o preço: <b>${num(custo)} cr</b>. A escolha fica registrada.`, 'gold');
        } else { danoJogador(0.15, '✴️ Sem créditos para o preço, a marca cobrou em vida. A escolha fica registrada.'); }
        salvar(); concluirObjetivo('Você pagou o preço da Escolha.');
      }
      if (!o.escolha && pisou(violeta, 2.0)) {
        o.escolha = 'luta';
        log('✴️ Você escolheu lutar: a câmara inteira acordou. Derrube todos!', 'bad');
        Audio8.sfx('boom');
        grupo([[-16, -14], [-2, -14], [-16, -2], [-2, -2], [-9, -14.5], [-16, -8], [-2, -8], [-9, -1.5]], 'escolha');
      }
      if (o.escolha === 'luta' && !meus().some(m => !m.dead && m.qmPapel === 'escolha')) {
        concluirObjetivo('Você pagou a Escolha lutando, e venceu.');
      }
    }
  }
  function objetivoTexto() {
    if (!run) return '';
    const F = FAIXAS[run.f], o = run.obj, v = vivos().length;
    if (run.acabou) return 'Saia pelo arco de luz ao sul';
    if (run.etapa === 'marca') return 'Pise na marca dourada do chão';
    if (run.etapa === 'corr1') return `Atravesse o corredor · restam ${v}`;
    if (run.etapa === 'camara') {
      if (run.f === 0) return `Placas: ${o.ordem.map((i, k) => k < o.prox ? '✓' : SIM_ICONE[objPecas[0].placas[i].sim]).join(' ')}`;
      if (run.f === 1) { const n = o.acesos.filter(Boolean).length;
        return o.luzAte > time ? `Leve a luz! Braseiros ${n}/4 · ${Math.ceil(o.luzAte - time)}s` : `Pegue a luz no centro · braseiros ${n}/4`; }
      if (run.f === 2) return time < o.mostrandoAte ? 'Ouça os sinos…' : `Repita os sinos ${o.prox}/${o.seq.length}`;
      if (run.f === 3) return time < o.mostrandoAte ? 'Veja a sequência…' : `Repita nas placas ${o.prox}/${o.seq.length}`;
      if (run.f === 4) return `Pilares acesos ${o.acesoAte.filter(t => t > time).length}/4`;
      if (run.f === 5) return o.escolha === 'luta' ? `Derrube todos · restam ${meus().filter(m => !m.dead && m.qmPapel === 'escolha').length}` : 'Dourada paga · violeta luta';
    }
    if (run.etapa === 'corr2') return `Corredor do guardião · restam ${v}`;
    if (run.etapa === 'final') {
      const cristais = cristaisVivos().length;
      if (run.f === 5) return cristais ? `Thornox imune · quebre os cristais ${cristais}` : 'Coroa exposta: liberte o Thornox';
      return `${F.mini[1]} · restam ${v}`;
    }
    return F.objetivo;
  }

  // ---------------- etapas: spawn por sala, só quando o jogador entra nela
  function tickEtapas(dt) {
    const [lx, lz] = local();
    if (run.etapa === 'marca') {
      if (Math.hypot(lx - 0, lz - 42) < 1.9) {
        run.etapa = 'corr1'; porta1.abrir = true; Audio8.sfx('level');
        log('✴️ A marca reconheceu você: as <b>grades subiram</b>. O corredor espera — e ele não está vazio.', 'gold');
      }
    } else if (run.etapa === 'corr1') {
      if (!run.spawnCorr && lz < 29) { run.spawnCorr = true; run.semente = 1;
        grupo([[0, 23], [-2, 16.5], [2, 15], [-6, 14.5], [-11.5, 14.5], [-11.5, 8]], 'corr1');
        log('✴️ Algo se mexeu no corredor e na curva…', 'bad'); Audio8.sfx('boom');
      }
      if (lx < 1 && lz < 1) {
        run.etapa = 'camara'; run.obj = novoObjetivo();
        log(`✴️ <b>Câmara de ${SIM_NOME[FAIXAS[run.f].sim]}:</b> ${FAIXAS[run.f].objetivo}. A porta de pedra negra só sobe com o objetivo feito.`, 'gold');
        if (run.f !== 5) { run.semente = 2; grupo([[-9, -14.5], [-16.5, -8], [-1.5, -8]], 'camara'); }
      }
    } else if (run.etapa === 'camara') {
      tickObjetivo(dt);
    } else if (run.etapa === 'corr2') {
      if (!run.spawnCorr2 && lx > 3.8) { run.spawnCorr2 = true; run.semente = 0;
        grupo([[6, -17], [9, -21], [6, -25]], 'corr2');
        const F = FAIXAS[run.f];
        criar(F.mini[0], 7.5, -30, 'guardiao');
        log(`✴️ <b>${F.mini[1]}</b> guarda o fim do corredor.`, 'bad'); Audio8.sfx('boom');
      }
      if (run.f === 4) {   /* no Vazio, os braseiros do corredor apagam um a um */
        braseirosCorr.forEach((b, i) => { b.alvo = lz < b.z + 6 ? 0 : 0.35; });
      }
      if (lz < -35) {
        run.etapa = 'final';
        if (run.f === 5) chamarChefe();
        else { const F = FAIXAS[run.f]; run.semente = 1;
          grupo([[-8, -40], [8, -40], [0, -37.5]], 'final');
          criar(F.mini[0], 0, -46, 'mini');
          log(`✴️ <b>${F.mini[1]}</b> espera diante da porta negra, com a marca acesa atrás dele.`, 'bad'); Audio8.sfx('boom');
        }
      }
    } else if (run.etapa === 'final') {
      mecanicasChefe(dt);
      const alvo = run.f === 5 ? chefeVivo() : vivos().find(m => m.qmPapel === 'mini');
      if (!alvo && !run.acabou) concluir();
    }
  }
  function chamarCristais(n) {
    [[-6, -49], [6, -49], [-6, -37], [6, -37]].slice(0, n).forEach(([lx, lz]) => criar('qm_cristal_coroa', lx, lz, 'cristal'));
    run.cristais = (run.cristais || 0) + 1;
  }
  function chamarChefe() {
    const chefe = criar('qm_thornox', 0, -45, 'chefe');
    run.chefe = chefe; run.escudos = 0; run.antecipaT = 7; run.golpeT = 10; run.aviso = null;
    chamarCristais(4);
    log('👑 <b>Thornox Coroado</b> surgiu diante da porta negra. <i>“Sentiu minha falta?”</i> Ele <b>antecipa cada golpe</b>: enquanto os <b>💠 Cristais da Coroa</b> estiverem de pé, ele é <b>imune</b>. Quebre os cristais — o alvo é a coroa, e vencer é libertar.', 'bad');
    log('✨ <b>Erya</b> (de longe): <i>“Não tente vencê-lo. Liberte-o.”</i>', 'sys');
    Audio8.sfx('boom');
  }
  function concluir() {
    if (!run || run.acabou) return;
    run.acabou = true; run.etapa = 'fim'; bau.visible = true;
    for (const m of vivos()) { burst(new THREE.Vector3(m.x, 1.2, m.z), FAIXAS[run.f].cor, 18, 5, 0.8); m.dead = true; scene.remove(m.model.g); if (m.model.qmDispose) m.model.qmDispose(); if (m.lab) m.lab.remove(); }
    mobs = mobs.filter(m => !m.qm);
    const F = FAIXAS[run.f];
    if (run.f === 5) {
      log('👑 A coroa de ossos se partiu. Sob a armadura negra havia só um homem velho e cansado. <i>“Eu tentei. Tudo. Tentei salvar vocês.”</i> — e ele se desfez em luz dourada. <b>Você não o venceu: você o libertou.</b>', 'gold');
      log('✨ <b>Erya:</b> <i>“Então é isso. Você escolheu. Foi exatamente assim que tudo começou.”</i>', 'sys');
    } else {
      log(`✴️ A faixa <b>${F.nome}</b> silenciou e o <b>baú</b> apareceu diante da porta negra. Saia pelo arco de luz ao sul, voltando pelos corredores.`, 'gold');
      log(`✨ <b>Erya</b> (de longe): <i>“${FAIXAS[Math.min(5, run.f + 1)].erya}”</i>`, 'sys');
    }
    premiar();
  }
  function resetPortas(abertas) {
    porta1.aberta = porta2.aberta = abertas ? 1 : 0;
    porta1.abrir = porta2.abrir = !!abertas;
    barras.position.y = porta1.aberta * 5.6;
    folhaNegra.position.y = porta2.aberta * 7.2;
  }
  function entrar(idx) {
    const F = FAIXAS[idx];
    if (!F || P.dead) return;
    if (P.lv < F.min) {
      Audio8.sfx('miss');
      log(`🔒 A faixa <b>${F.nome}</b> (${F.min}–${F.max}) ainda não se abre para você: ela pede <b>nível ${F.min}</b> e você está no <b>${P.lv}</b>. A marca não recusa por crueldade — ela espera. Volte quando estiver pronto.`, 'bad');
      return;
    }
    limpar(); aplicarTema(idx); resetPortas(false); bau.visible = false;
    if (typeof autoStop === 'function') autoStop('');   /* caça do mapa anterior puxaria contra a parede */
    P.x = ENTRADA.x; P.z = ENTRADA.z; P.y = 0; P.vy = 0; P.face = Math.PI;
    camS.yaw = 0; camS.x = P.x; camS.z = P.z; camS.y = 0;
    if (camDistAntes === null) camDistAntes = camS.dist; camS.dist = Math.min(camS.dist || 10, 10);
    P.protT = time + 3; Audio8.sfx('warp'); leaveT = 1.5; armada = true;   /* nasce a 2,2 m do arco: voltar para trás sai */
    run = { f: idx, mobLv: Math.max(F.min, Math.min(F.max, P.lv)), etapa: 'marca', obj: null,
      fim: time + TEMPO, acabou: false, pago: false, chefe: null, escudos: 0, cristais: 0, aviso: null, antecipaT: 0, golpeT: 0, semente: 0 };
    mostrarHud(true);
    log(`✴️ <b>Catacumba da Quinta Marca — ${F.nome} (${F.min}–${F.max}).</b> Túneis sob a Cidade sem Nome: vestíbulo, corredor, câmara do objetivo, a porta de pedra negra e a câmara do chefe. Objetivo da faixa: <b>${F.objetivo.toLowerCase()}</b>. <b>${TEMPO / 60} minutos</b>, sozinho. A caça automática foi desligada aqui dentro.`, 'gold');
    log(`✨ Uma presença luminosa espera no fundo. <b>Erya:</b> <i>“${F.erya}”</i>`, 'sys');
    if (idx === 4) log('🕯️ As tochas começam a apagar, uma a uma…', 'bad');
  }
  function sair(msg) {
    limpar(); run = null; mostrarHud(false); fogNormal(); bau.visible = false;
    if (camDistAntes) { camS.dist = camDistAntes; camDistAntes = null; }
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
      log('👑 A coroa de ossos <b>pulsou</b> e chamou novos <b>💠 Cristais da Coroa</b>. Ele voltou a ficar <b>imune</b>: quebre os cristais de novo.', 'bad');
      Audio8.sfx('warp');
    }
    if ((run.antecipaT -= dt) <= 0) {
      run.antecipaT = 9 + Math.random() * 3;
      const a = Math.atan2(P.x - ch.x, P.z - ch.z) + (Math.random() < 0.5 ? 1.9 : -1.9);
      burst(new THREE.Vector3(ch.x, 2, ch.z), 0xb070ff, 34, 6, 0.8);
      ch.x = Math.max(M.x - 11, Math.min(M.x + 11, P.x + Math.sin(a) * 4.2));
      ch.z = Math.max(M.z - 49, Math.min(M.z - 37, P.z + Math.cos(a) * 4.2));
      ch.face = Math.atan2(P.x - ch.x, P.z - ch.z); ch.atkCd = Math.max(ch.atkCd || 0, 0.9);
      burst(new THREE.Vector3(ch.x, 2, ch.z), 0xf2c86a, 34, 6, 0.8);
      if (typeof floater === 'function') floater(ch.x, 5.4, ch.z, 'Ele já sabia.', 'miss');
      Audio8.sfx('warp');
    }
    if (run.aviso) {
      const av = run.aviso; av.t += dt;
      avisoGrp.visible = true; avisoGrp.position.set(av.x, 0, av.z);
      const p = Math.min(1, av.t / 1.6); avisoCheio.scale.setScalar(Math.max(0.02, p));
      if (av.t >= 1.6) {
        run.aviso = null; avisoGrp.visible = false;
        burst(new THREE.Vector3(av.x, 1, av.z), 0xb070ff, 46, 8, 0.9); Audio8.sfx('boom');
        if (!P.dead && Math.hypot(P.x - av.x, P.z - av.z) < 5 && !(P.dashT > 0)) {
          danoJogador(0.2, '👑 O golpe caiu <b>onde você estava</b>: ele antecipou o seu passo. Saia do círculo violeta!');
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
    anelMarca.material.opacity = run && run.etapa === 'marca' ? 0.55 + Math.sin(t * 3.4) * 0.3 : 0.25;
    anelMarca.scale.setScalar(run && run.etapa === 'marca' ? 1 + Math.sin(t * 3.4) * 0.05 : 1);
    medalhao.material.opacity = 0.86 + Math.sin(t * 1.4) * 0.08;
    aneis.forEach((a, i) => { a.material.opacity = 0.3 + Math.sin(t * 1.8 + i * 1.3) * 0.16; });
    estelas.forEach((e, i) => {
      e.brilho.material.opacity += ((e.aceso > 0.5 ? 0.5 + Math.sin(t * 2.4 + i) * 0.16 : 0.04) - e.brilho.material.opacity) * Math.min(1, dt * 2);
      e.placaMat.color.setScalar(e.aceso > 0.5 ? 1 : 0.38);
    });
    for (const b of [...braseirosCorr, ...braseirosChefe,
      ...(temaAtual === 1 ? [objPecas[1].fonte, ...objPecas[1].alvos] : [])]) {
      b.nivel += ((b.alvo ?? 1) - b.nivel) * Math.min(1, dt * (b.alvo ? 1.8 : 0.7));
      const n = Math.max(0, b.nivel), trem = 0.88 + Math.sin(t * 11 + b.x) * 0.14 + Math.sin(t * 23 + b.z) * 0.06;
      b.chama.visible = n > 0.03; b.chama.material.opacity = 0.95 * n;
      b.chama.scale.set(1.4 * n * trem, 2.3 * n * (2 - trem) * 0.72 + 0.5 * n, 1);
      b.brasa.material.color.setHSL(0.06, 1, 0.12 + 0.42 * n);
      b.luzChao.material.opacity = 0.32 * n * trem;
    }
    eryaNucleo.position.y = 1.35 + Math.sin(t * 1.5) * 0.14;
    eryaHalo.material.opacity = 0.72 + Math.sin(t * 1.5) * 0.16;
    eryaHalo.scale.set(3.5 + Math.sin(t * 1.5) * 0.35, 4.5 + Math.sin(t * 1.5) * 0.45, 1);
    luzErya.intensity = 0.75 + Math.sin(t * 1.5) * 0.2;
    luzSaida.material.opacity = 0.45 + Math.sin(t * 2) * 0.14;
    if (solNegro.visible) { solNegro.userData.raios.rotation.z = t * 0.05;
      solNegro.userData.coroa.material.opacity = 0.72 + Math.sin(t * 1.7) * 0.18; }
    if (bau.visible && bau.userData.gema) bau.userData.gema.rotation.y = t * 2.2;
    /* portas subindo (e nunca refechando no meio da corrida) */
    for (const [p, folha, alt] of [[porta1, barras, 5.6], [porta2, folhaNegra, 7.2]]) {
      if (p.abrir && p.aberta < 1) { p.aberta = Math.min(1, p.aberta + dt * 0.45); folha.position.y = p.aberta * alt; }
    }
    portaNegra.userData.halo.material.opacity = porta2.aberta > 0.7 ? 0.15 : 0.4 + Math.sin(t * 2.1) * 0.12;
    /* peças do objetivo acendendo */
    if (temaAtual >= 0) {
      const pecas = temaAtual === 0 || temaAtual === 3 ? objPecas[temaAtual].placas
        : temaAtual === 2 ? objPecas[2].sinos : temaAtual === 5 ? [objPecas[5].dourada, objPecas[5].violeta] : [];
      for (const p of pecas) {
        const alvo = p.acesa ? 0.75 : 0.12;
        p.brilho.material.opacity += (alvo - p.brilho.material.opacity) * Math.min(1, dt * 6);
        if (p.anelM) p.anelM.opacity = p.acesa ? 0.95 : 0.35 + Math.sin(t * 2.6) * 0.1;
        if (p.placa && p.placa.anelM) p.placa.anelM.opacity = p.acesa ? 0.95 : 0.35;
        if (p.sino) { p.balanco = Math.max(0, (p.balanco || 0) - dt * 0.7);
          p.sino.rotation.z = Math.sin(t * 7) * 0.38 * p.balanco; }
      }
      if (temaAtual === 4 && run && run.obj) {
        objPecas[4].pilares.forEach((p, i) => {
          const aceso = run.obj.acesoAte[i] > t, resta = aceso ? Math.min(1, (run.obj.acesoAte[i] - t) / 22) : 0;
          p.orbe.rotation.y = t * 1.8; p.orbe.position.y = 4.15 + Math.sin(t * 2 + i) * 0.1;
          p.orbeM.color.setHex(aceso ? 0xc890ff : 0x2a1a4a);
          p.brilho.material.opacity = aceso ? 0.25 + resta * 0.55 : 0.03;
          p.anelM.opacity = aceso ? 0.95 : 0.3 + Math.sin(t * 2.6 + i) * 0.1;
        });
        objPecas[4].armadilhas.forEach((a, i) => { a.m.opacity = 0.16 + Math.abs(Math.sin(t * 2.2 + i * 1.3)) * 0.2; });
      }
      if (temaAtual === 1 && run && run.obj) {
        const comLuz = run.obj.luzAte > t;
        haloJogador.visible = comLuz;
        if (comLuz) { haloJogador.position.set(P.x, P.y + 1.6, P.z);
          haloJogador.material.opacity = 0.35 + Math.min(0.4, (run.obj.luzAte - t) / 12 * 0.4); }
      } else haloJogador.visible = false;
    }
    luzJogador.position.set(P.x - M.x, 4.6, P.z - M.z);
    const pos = poeiraGeo.attributes.position;
    for (let i = 0; i < NPOEIRA; i++) {
      let y = pos.getY(i) + dt * 0.2; if (y > 6.8) y = 0.4;
      pos.setY(i, y);
    }
    pos.needsUpdate = true;
  }
  function update(dt) {
    const estaDentro = dentro();
    g.visible = estaDentro;
    if (!estaDentro) {
      if (run) { limpar(); run = null; mostrarHud(false); fogNormal(); bau.visible = false;
        if (camDistAntes) { camS.dist = camDistAntes; camDistAntes = null; } }
      return;
    }
    fogDaSala();
    if (!run) { /* voltou para dentro sem corrida (recarregou): portas abertas, só sair */
      run = { f: 0, mobLv: 1, etapa: 'fim', obj: { feito: true }, fim: time, acabou: true, pago: true };
      if (temaAtual < 0) aplicarTema(0);
      resetPortas(true); mostrarHud(true); armada = true;
    }
    animarSala(dt);
    if (P.dead) { if (meus().length) limpar(); mostrarHud(false); return; }
    const F = FAIXAS[run.f], falta = run.fim - time;
    if (!run.acabou) {
      if (falta <= 0) { sair('✴️ A marca se fechou e os túneis o devolveram ao Limiar, com o que você já tinha pegado.'); return; }
      tickEtapas(dt);
    }
    const txt = `<div>✴️ <b>${F.nome}</b>${run.acabou ? '' : ` · <b class="${falta < 60 ? 'pouco' : ''}">⏳ ${mmss(falta)}</b>`}</div><div class="qm-obj">${objetivoTexto()}</div>`;
    if (txt !== hudTxt) { hudTxt = txt; hud.innerHTML = txt; }
    leaveT -= dt;
    const dS = Math.hypot(P.x - SAIDA_IN.x, P.z - SAIDA_IN.z);
    if (dS > 4.5) armada = true;
    if (leaveT <= 0 && armada && !P.dead && dS < 1.7) sair(run.acabou ? '✴️ Você saiu da Catacumba da Quinta Marca.' : '✴️ Você saiu da Catacumba da Quinta Marca no meio da faixa. O baú fica para quando limpar a faixa.');
  }
  function minimap(mg) {
    const W = mg.canvas.width, H = mg.canvas.height, s = Math.min(W / 44, H / 112), cx = W / 2 + 2 * s, cz = H / 2;
    mg.fillStyle = '#0c0913'; mg.fillRect(0, 0, W, H);
    mg.fillStyle = '#241f33';
    for (const [x1, z1, x2, z2] of RETS) mg.fillRect(cx + x1 * s, cz + z1 * s, (x2 - x1) * s, (z2 - z1) * s);
    mg.strokeStyle = 'rgba(242,200,106,.5)'; mg.lineWidth = 1;
    for (const [x1, z1, x2, z2] of RETS) mg.strokeRect(cx + x1 * s, cz + z1 * s, (x2 - x1) * s, (z2 - z1) * s);
    mg.fillStyle = porta1.aberta > 0.7 ? '#5a8a5a' : '#c8a050'; mg.fillRect(cx - 3.5 * s, cz + 33.4 * s, 7 * s, 2);
    mg.fillStyle = porta2.aberta > 0.7 ? '#5a8a5a' : '#b070ff'; mg.fillRect(cx + 1.6 * s, cz - 10.5 * s, 2, 8 * s);
    mg.fillStyle = '#ffe9a0'; mg.beginPath(); mg.arc(cx + 10.8 * s, cz - 46 * s, 2.5, 0, TAU); mg.fill();
    for (const m of meus()) if (!m.dead) {
      mg.fillStyle = m.qmPapel === 'cristal' ? '#c890ff' : m.qmPapel === 'chefe' || m.qmPapel === 'mini' || m.qmPapel === 'guardiao' ? '#ff4040' : '#ff9a9a';
      mg.beginPath(); mg.arc(cx + (m.x - M.x) * s, cz + (m.z - M.z) * s, m.qmPapel === 'chefe' ? 4 : 2.2, 0, TAU); mg.fill();
    }
    mg.fillStyle = '#fff'; mg.beginPath(); mg.arc(cx + (P.x - M.x) * s, cz + (P.z - M.z) * s, 3, 0, TAU); mg.fill();
    mg.fillStyle = '#ffe9c8'; mg.fillRect(cx - 4, cz + 50 * s, 8, 3);
    mg.textAlign = 'center'; mg.fillStyle = C.css; mg.font = 'bold 11px Georgia';
    mg.fillText(run ? `✴️ ${FAIXAS[run.f].nome}` : '✴️ Quinta Marca', W / 2, 13); mg.textAlign = 'left';
  }
  const api = { update, minimap, entrar, sair, bloqueia, camFora, saida: SAIDA, C, FAIXAS, versao: VERSAO,
    get correndo() { return !!(run && !run.acabou); },
    _t: { get run() { return run; }, bloqueia, camFora, objetivoTexto, entrar, sair, limpar, premiar, registro, PLANTA,
      portas: () => ({ p1: porta1.aberta, p2: porta2.aberta }), hud: () => hudTxt, versao: VERSAO } };
  MASMORRAS[C.zona] = api;

  // ---------------- o que vai para a Central das Masmorras (portal, enfeite e pregoeiro)
  const enfeite = (grp, brilho) => {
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
  const DG = [{ id: C.zona, nome: C.nome, sub: 'corredores e enigmas · 1–300 · Thornox', lv: 'Nv 1–300', lugar: 'A quinta marca · Erya espera',
    x: C.portal.x, z: C.portal.z, cor: C.cor, css: C.css, enfeite }];
  const PREG = {
    quintamarca: { nome: 'Arauto da Quinta Marca',
      fala: eu => {
        const q = P.dgSemana && P.dgSemana.quintamarca, melhor = q && typeof q === 'object' ? q.melhor : -1;
        return `🎩 <b>Chegue mais, ${eu}, mas chegue devagar.</b> Atrás desta porta ficam os túneis sob a <b>Cidade sem Nome</b> e a porta de pedra negra onde se lê: <i>“Aqui repousa aquilo que não deveria ter sido criado.”</i><br><br>` +
          `São <b>seis faixas</b>, uma para cada símbolo: <b>Túneis Antigos (1–50)</b> placas na ordem, <b>Luz (51–100)</b> carregar a luz, <b>Sombra (101–150)</b> repetir os sinos, <b>Memória (151–200)</b> repetir a sequência, <b>Vazio (201–250)</b> pilares contra o tempo e <b>Escolha (251–300)</b> pagar ou lutar, onde espera o <b>Thornox Coroado</b> — ele antecipa cada golpe, e o alvo é a <b>coroa</b>.<br><br>` +
          `Cada faixa é um caminho: <b>vestíbulo, corredor, câmara do objetivo, a porta negra e a câmara do chefe</b>, em <b>15 minutos</b>, sozinho. Matar ajuda, mas <b>a porta só abre com o objetivo feito</b>. Faixa acima do seu nível fica <b>trancada</b>. O baú cheio vale <b>${BAUS_DIA} vezes por dia</b> em cada faixa.` +
          (melhor >= 0 ? `<br><small>Você já limpou até a faixa <b>${FAIXAS[melhor].nome}</b>.</small>` : '') +
          `<br><small>Lá dentro, uma presença espera no fundo. Ela diz que você demorou.</small>`;
      },
      ops: () => FAIXAS.map((F, i) => ({
        label: `${P.lv >= F.min ? '✴️' : '🔒'} ${F.nome} · ${F.min}–${F.max}${P.lv >= F.min ? '' : ` (pede nível ${F.min})`}`,
        fn: () => { entrar(i); } })) },
  };
  return { DG, PREG, api, FAIXAS, bloqueia, camFora, versao: VERSAO };
})();
