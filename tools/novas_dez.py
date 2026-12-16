"""Obras novas do Instagram (15/10 a 15/12/2026), de ../_ref/ig-dez. Entram no topo de assets/js/obras.js.
Uso: python tools/novas_dez.py"""
import os, json, re
from PIL import Image, ImageOps
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(os.path.dirname(SITE), '_ref', 'ig-dez')
OBRAS = os.path.join(SITE, 'assets', 'obras')
NOVAS = [  # arquivo (data_codigo_quadro), categoria, legenda
    ('2026-12-02_DgcdBXBJVhZ_2', 'real', 'Gladiador, trabalho premiado'),
    ('2026-12-11_DgzTV-QJbAN_1', 'fech', 'São Jorge, 1ª sessão'),
    ('2026-11-25_DgJQkIoJT4B_1', 'fech', 'Costas da Letícia, concluídas'),
    ('2026-11-30_DgYkAI9pbCd_1', 'cob', 'Cobertura old school'),
    ('2026-11-19_Df7qCNFpbSk_2', 'fech', 'Fênix nas costas'),
    ('2026-11-16_Df0NarLmjJm_1', 'cob', 'Leão, reforma e cobertura'),
    ('2026-11-14_DfuFmDCJfCO_2', 'cob', 'Maori reformado'),
    ('2026-11-10_Dfj7basJf4p_4', 'black', 'Geométrico e floral na perna'),
    ('2026-12-01_Dga1OCTJe6L_2', 'real', 'Coraline cicatrizada'),
    ('2026-11-22_DgDtCitpWke_1', 'black', 'Rosas e mandalas'),
    ('2026-10-18_DeoxbSRESET_1', 'real', 'Catrina no braço'),
    ('2026-10-16_DejgqTgILhA_1', 'real', 'Arte autoral na perna'),
]
def main():
    novos = []
    for k, (arq, cat, leg) in enumerate(NOVAS, 1):
        im = ImageOps.exif_transpose(Image.open(os.path.join(REF, arq + '.jpg'))).convert('RGB')
        nome = f'n{k:02d}'
        for w in (640, 1280):
            c = im.copy()
            if c.width > w: c = c.resize((w, round(c.height * w / c.width)), Image.LANCZOS)
            c.save(os.path.join(OBRAS, f'{nome}-{w}.webp'), 'WEBP', quality=80, method=6)
        novos.append({'f': nome, 'c': cat, 't': leg, 'r': round(im.width / im.height, 3)})
    p = os.path.join(SITE, 'assets', 'js', 'obras.js')
    velhos = json.loads(re.search(r'=(\[.*\]);', open(p, encoding='utf8').read(), re.S).group(1))
    velhos = [o for o in velhos if not o['f'].startswith('n')]
    tudo = novos + velhos
    open(p, 'w', encoding='utf8').write('window.OBRAS=' + json.dumps(tudo, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print(len(tudo), 'obras')
main()
