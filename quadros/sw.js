// Guarda o jogo no celular para não baixar tudo de novo a cada vez que abre.
// Gerado por ferramentas/versionar.py (versão 20c794510b-3eb23def38).
//
// - Os arquivos grandes têm a impressão digital no nome (kx-....wasm,
//   jogo-....pck): se estão guardados, saem do celular, sem internet.
// - A página (index.html) sai da cópia guardada na hora; a versão nova é
//   buscada por trás e vale na próxima vez que o jogo abrir.
// - Numa versão nova, só os arquivos que mudaram são baixados; os que saíram
//   da lista são apagados.
const CAIXA = 'kravenox-quadros';
const ARQUIVOS = ["jogo-3eb23def38.pck", "kx-20c794510b.audio.position.worklet.js", "kx-20c794510b.audio.worklet.js", "kx-20c794510b.js", "kx-20c794510b.wasm", "index.png", "index.icon.png", "index.apple-touch-icon.png"];
// Músicas: baixadas só quando tocam (ou aos poucos, por trás) e guardadas.
const MUSICAS = ["mus-abismo-29258236.m4a", "mus-alem-e0f82796.m4a", "mus-antigo-6b2fc1c5.m4a", "mus-aster-7a764d3c.m4a", "mus-batalha-775d6ca7.m4a", "mus-biblioteca-e0c9b8c5.m4a", "mus-chefe-6db057f4.m4a", "mus-cidade-439ed805.m4a", "mus-entre-d3492e69.m4a", "mus-espinhos-e8f93477.m4a", "mus-estrelas-b09821ae.m4a", "mus-floresta-c01c4042.m4a", "mus-fortaleza-f40c997b.m4a", "mus-gameover-0b915d86.m4a", "mus-guerra-31cf98a0.m4a", "mus-guerraMundos-49f9454e.m4a", "mus-origem-4d593875.m4a", "mus-primeiro-4f7da422.m4a", "mus-primeiroMundo-3859ebe9.m4a", "mus-reiVazio-b08b2ba4.m4a", "mus-reino-48ee3f04.m4a", "mus-semNome-b91b46b5.m4a", "mus-valdora-2e6681da.m4a", "mus-vale-420f2496.m4a", "mus-vitoria-e95021c4.m4a"];

self.addEventListener('install', (ev) => {
	ev.waitUntil((async () => {
		const c = await caches.open(CAIXA);
		for (const a of ARQUIVOS) {
			if (!(await c.match(a))) {
				try { await c.add(a); } catch (e) { /* baixa depois, quando o jogo pedir */ }
			}
		}
		// a página também, já na primeira visita (antes só na segunda abertura
		// o jogo passava a funcionar sem internet)
		try {
			const r = await fetch('index.html', { cache: 'no-store' });
			if (r.ok) await c.put('index.html', r);
		} catch (e) { /* fica para a próxima */ }
		self.skipWaiting();
	})());
});

self.addEventListener('activate', (ev) => {
	ev.waitUntil((async () => {
		const c = await caches.open(CAIXA);
		const fica = new Set(ARQUIVOS.concat(MUSICAS).map((a) => new URL(a, self.registration.scope).href));
		fica.add(new URL('index.html', self.registration.scope).href);
		fica.add(self.registration.scope);
		for (const req of await c.keys()) {
			if (!fica.has(req.url.split('?')[0])) await c.delete(req);
		}
		// caixas do service worker antigo do Godot
		for (const k of await caches.keys()) {
			if (k.startsWith('Kravenox: Quadro')) await caches.delete(k);
		}
		await self.clients.claim();
	})());
});

self.addEventListener('fetch', (ev) => {
	const url = new URL(ev.request.url);
	if (ev.request.method !== 'GET' || !url.href.startsWith(self.registration.scope)) return;
	const nome = url.pathname.split('/').pop();
	// só a página deste jogo (outros jogos em subpastas cuidam das suas)
	const pagina = url.href.split('?')[0];
	if (pagina === self.registration.scope || pagina === self.registration.scope + 'index.html') {
		// A página é pequena: tenta a nova primeiro (assim a versão nova já vale
		// nesta abertura). Se a internet não responder em 2,5 s, ou não houver
		// internet, abre a cópia guardada. A nova continua sendo guardada por trás.
		const caixa = caches.open(CAIXA);
		const nova = fetch(ev.request, { cache: 'no-store' }).then(async (r) => {
			if (r.ok && (r.headers.get('content-type') || '').includes('text/html')) await (await caixa).put('index.html', r.clone());
			return r;
		});
		ev.waitUntil(nova.then(() => {}, () => {}));
		ev.respondWith((async () => {
			const prazo = new Promise((ok) => setTimeout(() => ok(null), 2500));
			const r = await Promise.race([nova.then((x) => (x.ok ? x.clone() : null), () => null), prazo]);
			if (r) return r;
			const guardada = await (await caixa).match('index.html');
			if (guardada) return guardada;
			try { return await nova; } catch (e) { return Response.error(); }
		})());
		return;
	}
	if (ARQUIVOS.includes(nome) || MUSICAS.includes(nome)) {
		ev.respondWith((async () => {
			const c = await caches.open(CAIXA);
			const guardado = await c.match(nome);
			if (guardado) return guardado;
			const r = await fetch(ev.request);
			if (r.ok) c.put(nome, r.clone());
			return r;
		})());
	}
});
