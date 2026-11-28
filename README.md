# Site ModaCapelli by Renata (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- Logo: `python3 assets-src/logo_gen.py` gera `logo.svg` e `marca.svg` (vetor da placa oval da fachada; letra base Allura em `../docs/fonts/`).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html` (vazio na prévia: o salão só divulga o fixo 031 273151).
- Horários: objeto `ORARI` (minutos desde meia-noite, Europe/Rome), tirado da placa da porta; a confirmar. Teste com `?t=10:00&d=2` (d: 0 = domingo).
- Fotos: posts do Instagram @modacapellibyrenata (HD), só para a prévia. `rituale-anticaduta.jpg` foi recortada para tirar o texto do post.
