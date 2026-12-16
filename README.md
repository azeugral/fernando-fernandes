# Fernando Fernandes · Tatuador premiado

Site de apresentação do tatuador **Fernando Fernandes** (@fernandofernandestattoo), preto e cinza / blackwork. Atende em São Paulo, com hora marcada (desde 16/12/2026 o site mostra só "São Paulo", como a bio).

Versão 2 (14/10/2026), redesenhada a partir de sites premiados de tatuadores (Rui Tattoo e Vitalina no Awwwards, Dr. Woo):

- **Hero** em tela cheia sem foto: uma fumaça de tinta em preto e cinza, sem interação com o mouse. No desktop ela é gerada em WebGL (`assets/js/tinta.js`). Em celular e tablet (tela até 760 px ou toque) toca um MP4 em loop renderizado do mesmo shader: `tinta-celular.mp4` em pé (540×1170) e `tinta-deitado.mp4` deitado (1280×590), 12 s, 0,7–0,8 MB cada. Sem WebGL nem vídeo, fica o pôster ou um degradê. Por cima, o nome gigante ajustado à largura e três informações em linha.
- **Portfólio** em grade rígida 4:5 (4, 3 ou 2 colunas), com legenda centralizada sem numeração, filtros e tela cheia. São 84 obras (12 novas em 16/12/2026), para a grade fechar certinha em 4, 3 e 2 colunas.
- Seções: Sobre, Portfólio, Destaque (3º lugar na Coliseu Expo Tattoo), Processo + guia da sessão longa, Serviços, Além da tattoo, Avaliações, Orçamento (vira mensagem no WhatsApp) e Contato.
- Playfair condensada + IBM Plex Sans + JetBrains Mono; tinta, papel e vermelho de prova.

Páginas: `index.html`, `portfolio.html` (84 obras), `404.html`.

## Fontes do conteúdo

- Instagram, 168 posts mais recentes (14/10/2026): bio, legendas e fotos. Card "Gravura no vidro": as 3 fotos do post DLQCZGsMztN (espelho com crisântemos e cobra, 23/06/2025), em `../_ref/vidro`. Card "Mesa feita à mão": post 127 (DXOYdP5jgTN), em que ele mostra a mesa que fez do zero e oferece "Quer uma mesa? Outros móveis?". É o único post sobre móveis.
- Perfil do Google: telefone, nota 5,0 com 21 avaliações, descrição. O endereço antigo da ficha (Rua Solon, 191, Bom Retiro) foi trocado em 16/10/2026 pelo novo, informado pelo próprio cliente: Avenida Nossa Senhora do Ó, 865. Bairro e CEP vêm do Correios (ViaCEP).

Tudo no site vem do Instagram dele (bio e legendas) ou da ficha do Google, que tem o mesmo telefone do Instagram. Foram retirados por não serem dele: a matéria do g1 (outro Fernando Fernandes, de Praia Grande), a "mentoria" (no post ele era o aluno) e "passou por estúdios conceituados" (texto da irmã).

## Atualização de 16/12/2026 (Instagram de 15/10 a 15/12)

- WhatsApp trocado para **(11) 92729-9997**, o link da bio atual (o antigo, 91161-8013, segue só na ficha do Google).
- Card de serviço: saiu o fechamento de braço por R$ 1.300 e entrou a promoção de fim de ano do post Dg-kdBgh1FC (15/12): **antebraço interno ou externo por R$ 500**. Agenda de 2027 aberta (post DgpSodbpbru).
- 12 obras novas no topo do portfólio, geradas por `tools/novas_dez.py` a partir de `../_ref/ig-dez` (38 posts, `legendas.json`).
- Filtros do portfólio sem o número de obras.
- Desde 09/11 todos os posts estão marcados em **Carapicuíba** ("aqui no estúdio"), mas nenhum dá a rua. Por decisão do usuário (16/12), o site passou a mostrar só "São Paulo": saíram rua, CEP, bairro e o mapa. Ver CONFIRMAR 1.

## Ferramentas

- `tools/dominio.py URL` aponta canonical, og:url, og:image, JSON-LD, `sitemap.xml`, `robots.txt` e os caminhos do `404.html` para o endereço público. Hoje está em `https://azeugral.github.io/fernando-fernandes/`. Quando o domínio chegar: `python tools/dominio.py https://dominio/`, commit e push.

- `tools/gerar_video.py` renderiza os MP4 do celular e o pôster a partir de `tinta.js` (Playwright + Brave + ffmpeg do imageio-ffmpeg). Rodar de novo se mexer no shader.

- `tools/processar.py` gera `assets/obras`, `assets/js/obras.js`, `assets/img`, favicons e `og.jpg` a partir de `../_ref/ig` (fora do repositório). Para trocar o portfólio, edite a lista `PORTFOLIO` e rode `python tools/processar.py`.

## CONFIRMAR antes do domínio

1. **Estúdio**: desde nov/2026 os posts são marcados em Carapicuíba; falta o endereço novo. O endereço de outubro é a Av. Nossa Senhora do Ó, 865 (Limão). O estúdio tem nome próprio? Atende em mais algum lugar? A ficha do Google ainda mostra a Rua Solon e precisa ser atualizada por ele.
2. **Horário de atendimento**: o site diz só "com hora marcada".
3. **Antebraço por R$ 500**: promoção de fim de ano (post de 15/12). Trocar quando acabar.
4. **Textos do Sobre e do Processo**: foram montados a partir das legendas e da descrição do Google. Ele precisa ler e aprovar.
5. **Além da tattoo**: a gravura no vidro e as artes disponíveis estão em posts dele. Os móveis aparecem em um post só (a mesa do Sutura Ink): ele ainda faz sob encomenda?
6. Logo: ele não tem logo além do nome. O monograma "FF" do favicon foi feito para o site.
7. Domínio: o site já está indexável (sem `noindex`, com sitemap). Ao ligar o domínio, rodar `tools/dominio.py` e cadastrar no Search Console.
