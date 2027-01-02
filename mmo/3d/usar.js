// =====================================================================
//  🖱️ Clicar no que se usa (02/01/2027). Um amigo do Rone, no computador: "o quadro de quest não abre se você clicar nele, apenas com o F".
//  O clique só conhecia bicho, gente e chão: quadro, baú, placa de ranking, estante, bancada, canteiro... tudo isso era chão, e o herói ficava parado.
//   - Cada arquivo que tem coisa de usar conta onde ela está: usaveis() devolve [{ x, z, h (altura), l (meia largura), r (de quão perto abre), nome, fn, para }].
//   - Clicou de longe: o herói vai até lá e abre ao chegar. Clicou de perto: abre na hora. No celular, tocar nela também vale.
//   - Coisa que só existe de perto (canteiro, criação, porta da Torre): basta o nearest() dela devolver x e z, que o clique acha.
// =====================================================================
'use strict';
const Usar = (() => {
  const tem = f => { try { return f() || []; } catch (e) { return []; } };
  const FONTES = [
    () => typeof Quests !== 'undefined' && Quests.usaveis(), () => typeof Ranking !== 'undefined' && Ranking.usaveis(), () => typeof Livros !== 'undefined' && Livros.usaveis(), () => typeof Mascotes !== 'undefined' && Mascotes.usaveis(),
    () => typeof Eventos !== 'undefined' && Eventos.usaveis(), () => typeof Praia !== 'undefined' && Praia.usaveis(), () => typeof Memorias !== 'undefined' && Memorias.usaveis(), () => typeof Casa !== 'undefined' && Casa.usaveis(),
    () => typeof Comodos !== 'undefined' && Comodos.usaveis(), () => typeof Castelo !== 'undefined' && Castelo.usaveis(),
  ];
  let alvo = null, guarda = [], guardaT = -1;
  const longe = c => Math.hypot(c.x - P.x, c.z - P.z);
  /* a lista muda devagar: refaz no máximo três vezes por segundo (o cursor pergunta a toda hora) */
  function lista() {
    const ag = performance.now(); if (ag - guardaT > 330) { guardaT = ag; guarda = FONTES.flatMap(tem).filter(c => longe(c) < 45 && Math.abs((inTower(c.z) ? 1 : 0) - (inTower(P.z) ? 1 : 0)) < 1); }
    const u = typeof nearUse !== 'undefined' && nearUse; if (u && u.x !== undefined && !guarda.some(c => Math.hypot(c.x - u.x, c.z - u.z) < .8)) return [...guarda, { h: 1.7, l: 1.1, r: 99, nome: '', ...u }]; return guarda;
  }
  /* o que está debaixo do cursor: { tipo: 'coisa', o, s } (s menor = mais no meio), ou null */
  function perto(cx, cy, folga = 0) {
    let best = null; for (const c of lista()) {
      const y0 = c.y !== undefined ? c.y : inTower(c.z) ? P.y : groundY(c.x, c.z), a = toScreen(c.x, y0, c.z), b = toScreen(c.x, y0 + c.h, c.z); if (!a.vis && !b.vis) continue;
      const px = Math.max(4, (a.y - b.y) / c.h), mx = (a.x + b.x) / 2, lar = Math.max(14, c.l * px) + 4 + folga, fora = Math.abs(cx - mx); if (fora > lar || cy < b.y - 6 - folga || cy > a.y + 8 + folga) continue;
      const s = .34 + fora / lar * .5 + longe(c) * .003; if (!best || s < best.s) best = { tipo: 'coisa', o: c, s };
    } return best;
  }
  const abre = c => { alvo = null; P.face = Math.atan2(c.x - P.x, c.z - P.z); c.fn(); };
  function vai(c) {
    P.caca = P.falarCom = P.falarPovo = null; if (typeof AutoCaca !== 'undefined' && AutoCaca.on) AutoCaca.parar(''); if (AUTO.on) autoStop(''); ring(c.x, c.z, 1.1, 0xffcf40, .5); P.qGo = null; const d = longe(c);
    if (d < c.r) return abre(c); alvo = c; const k = Math.max(0, c.r - 1.7) / d,   /* quem anda sozinho para a 1,1 m do ponto: mira bem dentro do alcance, senão parava um palmo antes de abrir */
      q = c.para || { x: c.x + (P.x - c.x) * k, z: c.z + (P.z - c.z) * k }; P.qGo = { x: q.x, z: q.z, name: c.nome, quadro: c, clique: inTower(c.z) || undefined }; autoStart(true);
  }
  /* a cada quadro: chegou, abre; mudou de ideia (andou, clicou noutro lugar), esquece */
  function passo() { if (!alvo || dialogOpen) return; if (P.dead) { alvo = null; return; } if (longe(alvo) < alvo.r) { const c = alvo; P.qGo = null; if (AUTO.on) autoStop(''); abre(c); } else if (!P.qGo || P.qGo.quadro !== alvo) alvo = null; }
  return { perto, vai, passo, larga() { alvo = null; }, lista, get alvo() { return alvo; } };
})();
