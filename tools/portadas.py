#!/usr/bin/env python3
"""Genera las portadas del blog (img/blog/<slug>.jpg, 1200x630) con la identidad de Rubén Santos.
Uso: python3 tools/portadas.py   (agrega una entrada en PORTADAS para cada artículo nuevo)"""
import os
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
F = f'file://{ROOT}/assets/fonts/'

MOTIVOS = {
    'clave': '<g fill="none" stroke="#1a0805" stroke-width="22" stroke-linecap="round"><path d="M40 300 L300 120"/><path d="M120 330 L380 150"/></g>',
    'vinilo': '<circle cx="210" cy="210" r="200" fill="#120605"/><g fill="none" stroke="#2c1410" stroke-width="3">' + ''.join(f'<circle cx="210" cy="210" r="{r}"/>' for r in range(70, 200, 14)) + '</g><circle cx="210" cy="210" r="62" fill="#d7261e"/><circle cx="210" cy="210" r="8" fill="#ffc93c"/>',
    'conga': '<path d="M130 60 L290 60 Q330 230 280 400 L140 400 Q90 230 130 60Z" fill="#7a2410"/><ellipse cx="210" cy="60" rx="80" ry="22" fill="#f1d9b5"/><g stroke="#ffc93c" stroke-width="8"><path d="M118 140 L302 140"/><path d="M110 300 L310 300"/></g>',
    'guitarra': '<ellipse cx="190" cy="300" rx="110" ry="100" fill="#7a2410"/><ellipse cx="190" cy="190" rx="78" ry="74" fill="#7a2410"/><circle cx="190" cy="250" r="34" fill="#120605"/><rect x="178" y="0" width="24" height="200" fill="#120605"/><g stroke="#ffc93c" stroke-width="2"><path d="M184 0 V340M190 0V340M196 0V340"/></g>',
    'micro': '<rect x="150" y="40" width="120" height="190" rx="60" fill="#120605"/><g stroke="#2c1410" stroke-width="5">' + ''.join(f'<path d="M156 {y} H264"/>' for y in range(70, 220, 16)) + '</g><path d="M120 170 Q120 290 210 290 Q300 290 300 170" fill="none" stroke="#120605" stroke-width="16"/><rect x="202" y="290" width="16" height="90" fill="#120605"/><rect x="150" y="372" width="120" height="16" rx="8" fill="#120605"/>',
    'timbal': '<ellipse cx="210" cy="150" rx="170" ry="50" fill="#f1d9b5"/><path d="M40 150 V300 Q210 360 380 300 V150" fill="#c9a24a"/><ellipse cx="210" cy="150" rx="170" ry="50" fill="none" stroke="#120605" stroke-width="8"/><g stroke="#120605" stroke-width="12" stroke-linecap="round"><path d="M90 20 L200 130"/><path d="M340 10 L240 125"/></g>',
    'rueda': ''.join(f'<circle cx="{210+150*__import__("math").cos(a*0.785)}" cy="{210+150*__import__("math").sin(a*0.785)}" r="26" fill="#120605"/>' for a in range(8)) + '<circle cx="210" cy="210" r="150" fill="none" stroke="#120605" stroke-width="6" stroke-dasharray="14 12"/>',
    'linea': '<path d="M0 210 H420" stroke="#120605" stroke-width="10" stroke-dasharray="30 18"/><circle cx="110" cy="210" r="46" fill="#120605"/><circle cx="310" cy="210" r="46" fill="#d7261e"/><path d="M150 170 Q210 110 270 170" fill="none" stroke="#120605" stroke-width="8"/><path d="M262 154 l10 18 -20 2z" fill="#120605"/>',
}

PORTADAS = [
    ('salsa-cubana-casino-rueda', 'Historia y estilos', 'CASINO', 'La salsa cubana', 'rueda'),
    ('salsa-en-linea-on1-on2', 'Historia y estilos', 'EN LÍNEA', 'On1 · On2', 'linea'),
    ('origen-de-la-salsa-del-son-a-nueva-york', 'Historia y estilos', 'DEL SON', 'a Nueva York', 'clave'),
    ('historia-de-la-bachata', 'Historia y estilos', 'BACHATA', 'De amargue al mundo', 'guitarra'),
    ('celia-cruz-biografia', 'Leyendas', 'CELIA CRUZ', '¡Azúcar!', 'micro'),
    ('hector-lavoe-biografia', 'Leyendas', 'LAVOE', 'El Cantante', 'vinilo'),
    ('juan-luis-guerra-biografia', 'Leyendas', 'JUAN LUIS GUERRA', 'Bachata Rosa', 'guitarra'),
    ('tito-puente-biografia', 'Leyendas', 'TITO PUENTE', 'Rey del timbal', 'timbal'),
]


def html(cat, titulo, sub, motivo):
    tam = 150 if len(titulo) <= 8 else 118 if len(titulo) <= 11 else 92 if len(titulo) <= 13 else 80
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url({F}anton-latin-400-normal.woff2)}}
@font-face{{font-family:P;src:url({F}permanent-marker-latin-400-normal.woff2)}}
@font-face{{font-family:M;font-weight:800;src:url({F}montserrat-latin-800-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;position:relative;background:radial-gradient(ellipse at 75% 60%,#5a1009,#160605 60%,#0b0605);font-family:M}}
.sol{{position:absolute;right:70px;top:80px;width:470px;height:470px;border-radius:50%;background:linear-gradient(135deg,#ffc93c,#f26a1b 55%,#d7261e)}}
.mot{{position:absolute;right:95px;top:105px;width:420px;height:420px}}
.palma{{position:absolute;left:-40px;top:-60px;width:300px;opacity:.12}}
.k{{position:absolute;left:70px;top:70px;font-size:20px;letter-spacing:.24em;color:#ffc93c;text-transform:uppercase}}
h1{{position:absolute;left:66px;top:150px;width:640px;font-family:A;font-weight:400;font-size:{tam}px;line-height:.95;color:#fff3df;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.s{{position:absolute;left:70px;bottom:120px;font-family:P;font-size:52px;background:linear-gradient(90deg,#d7261e,#f26a1b,#f9a01b);-webkit-background-clip:text;color:transparent;transform:rotate(-2deg)}}
.f{{position:absolute;left:70px;bottom:52px;font-size:18px;letter-spacing:.18em;color:#c7ae99;text-transform:uppercase}}
.b{{position:absolute;left:0;right:0;bottom:0;height:10px;background:linear-gradient(90deg,#d7261e,#f26a1b,#f9a01b)}}
</style></head><body><div class="sol"></div><svg class="mot" viewBox="0 0 420 420">{MOTIVOS[motivo]}</svg>
<div class="k">{cat}</div><h1>{titulo}</h1><div class="s">{sub}</div><div class="f">Rubén Santos · La Pista · Blog</div><div class="b"></div></body></html>'''


def main():
    os.makedirs(os.path.join(ROOT, 'img', 'blog'), exist_ok=True)
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = b.new_page(viewport={'width': 1200, 'height': 630})
        for slug, cat, t, s, m in PORTADAS:
            tmp = os.path.join(ROOT, '.portada-tmp.html')
            open(tmp, 'w', encoding='utf-8').write(html(cat, t, s, m))
            pg.goto('file://' + tmp); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            pg.screenshot(path=os.path.join(ROOT, 'img', 'blog', slug + '.jpg'), type='jpeg', quality=84)
            os.unlink(tmp)
            print('img/blog/' + slug + '.jpg')
        b.close()


if __name__ == '__main__':
    main()
