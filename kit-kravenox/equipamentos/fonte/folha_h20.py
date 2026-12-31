# As folhas do equipamento de nível 20:  python3 folha_h20.py FONTE.ttf [krav thor ...]      sem nomes, faz as seis e a folha com as 42 (folha-nivel20.jpg)
import os, sys
from PIL import Image, ImageDraw, ImageFont
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', ''); TTF = sys.argv[1]; f1, f2, f3 = (ImageFont.truetype(TTF, n) for n in (36, 18, 17)); P = 'arma capacete armadura luvas botas anel colar'.split()
N = {'krav': ('KRAVENOX · CASCA DE BREU', ['Espinho Solto', 'Crista de Breu', 'Casca do Abismo Raso', 'Garras de Breu', 'Passos Fundos', 'Anel de Espinho', 'Dente de Sombra']),
     'thor': ('THORNOX · PRIMEIRA LUZ', ['Cajado da Alvorada', 'Elmo do Amanhecer', 'Peitoral de Pedra Clara', 'Palmas de Luz', 'Grevas do Caminho Reto', 'Anel do Juramento', 'Medalha do Sol Baixo']),
     'lyra': ('LYRA · CANTIGA PEQUENA', ['Flauta de Junco', 'Laço da Memória', 'Vestido das Cantigas', 'Luvas de Lã Azul', 'Botinhas do Riacho', 'Anel de Fita', 'Pingente da Primeira Nota']),
     'sera': ('SERAPHYNE · PENA FRIA', ['Lâmina de Vidro Frio', 'Tiara de Pena Negra', 'Manto da Noite Calma', 'Luvas sem Som', 'Passos do Vazio', 'Anel da Lua Fina', 'Gota de Silêncio']),
     'erya': ('ERYA · BROTO LIVRE', ['Ramo que Escolhe', 'Coroa de Folhas', 'Túnica da Escolha', 'Luvas de Musgo', 'Sandálias de Raiz Nova', 'Anel do Broto', 'Semente Guardada']),
     'mae': ('A MÃE · FERRO DE CASA', ['Facão da Porta', 'Lenço de Ferro', 'Avental de Malha', 'Mãos que Seguram', 'Botas de Estrada', 'Aliança de Ferro', 'Chave de Casa'])}
def im(p, q, n): return Image.open(K + f'{q}/{p}.webp').convert('RGBA').resize((n, n), 1)
def meio(d, x, w, y, t, f, c): d.text((x + (w - d.textlength(t, font=f)) / 2, y), t, font=f, fill=c)
for k in (sys.argv[2:] or N):
    t, L = N[k]; W = 400; s = Image.new('RGB', (4 * W + 20, 76 + 2 * (W + 40)), (24, 20, 32)); d = ImageDraw.Draw(s); meio(d, 0, s.width, 18, t, f1, (250, 214, 140))
    for i, (p, nome) in enumerate(zip(P, L)): x = 10 + (i % 4) * W + (0 if i < 4 else W // 2); y = 76 + (i // 4) * (W + 40); a = im(f'{k}20_{p}', 512, W - 20); s.paste(a, (x + 10, y), a); b = im(f'{k}20_{p}', 128, 46); s.paste(b, (x + W - 58, y + 2), b); meio(d, x, W, y + W - 14, nome, f2, (222, 212, 232))
    s.save(K + f'folha-{k}20.jpg', quality=88)
if not sys.argv[2:]:
    W, H = 262, 356; s = Image.new('RGB', (7 * W + 20, 6 * H + 10), (24, 20, 32)); d = ImageDraw.Draw(s)
    for j, (k, (t, L)) in enumerate(N.items()):
        meio(d, 0, s.width, 16 + j * H, t, f1, (250, 214, 140))
        for i, (p, nome) in enumerate(zip(P, L)): a = im(f'{k}20_{p}', 512, W - 14); s.paste(a, (17 + i * W, 64 + j * H), a); meio(d, 10 + i * W, W, 64 + j * H + W - 12, nome, f3, (222, 212, 232))
    s.save(K + 'folha-nivel20.jpg', quality=88); print(s.size)
