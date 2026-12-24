// Guarda o jogo no celular para não baixar tudo de novo a cada vez que abre.
// Gerado por ferramentas/versionar.py (versão 20c794510b-1aa5b40b00).
//
// - Os arquivos grandes têm a impressão digital no nome (kx-....wasm,
//   jogo-....pck): se estão guardados, saem do celular, sem internet.
// - A página (index.html) sai da cópia guardada na hora; a versão nova é
//   buscada por trás e vale na próxima vez que o jogo abrir.
// - Numa versão nova, só os arquivos que mudaram são baixados; os que saíram
//   da lista são apagados.
const CAIXA = 'kravenox-quadros';
const ARQUIVOS = ["jogo-1aa5b40b00.pck", "kx-20c794510b.audio.position.worklet.js", "kx-20c794510b.audio.worklet.js", "kx-20c794510b.js", "kx-20c794510b.wasm", "kx-tela-barra-b5da4f2c.webp", "kx-tela-figura-fae72330.webp", "kx-tela-fundo-a515652a.jpg", "kx-tela-logo-en-0d132529.webp", "kx-tela-logo-pt-781f6d51.webp"];
// Músicas: baixadas só quando tocam (ou aos poucos, por trás) e guardadas.
const MUSICAS = ["mus-abertura-4d376ca0.m4a", "mus-abismo-caa17a15.m4a", "mus-alem-2c71696d.m4a", "mus-antigo-d4609da3.m4a", "mus-aster-177ed03a.m4a", "mus-auren-8951c7b7.m4a", "mus-batalha-990277fa.m4a", "mus-biblioteca-3b9a8f35.m4a", "mus-caos-a0708383.m4a", "mus-chefe-870e5cf2.m4a", "mus-cidade-02badb8c.m4a", "mus-despedida-0a81d1ff.m4a", "mus-entre-e71fc333.m4a", "mus-escolha-860f74bd.m4a", "mus-espinhos-69fa80ba.m4a", "mus-estrelas-094a03f3.m4a", "mus-floresta-a95328b6.m4a", "mus-fortaleza-1b65eb80.m4a", "mus-gameover-c60da029.m4a", "mus-guerra-97884e29.m4a", "mus-guerraMundos-2f145228.m4a", "mus-memoria-19c3c956.m4a", "mus-origem-7f1370e4.m4a", "mus-primeiro-d1bd0bd0.m4a", "mus-primeiroMundo-1d81135f.m4a", "mus-reiVazio-d17e3357.m4a", "mus-reino-baa2d8f4.m4a", "mus-semNome-5245faf5.m4a", "mus-seraphyne-0bd00c52.m4a", "mus-valdora-617c37cb.m4a", "mus-vale-4ad29755.m4a", "mus-vitoria-38bbdc8a.m4a"];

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
