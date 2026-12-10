# Gera vdra/c/index.html (versão para corretores) a partir de vdra/index.html.
# Rode depois de qualquer mudança na página principal:  python3 vdra/gerar-versao-corretores.py
import re, pathlib
d = pathlib.Path(__file__).parent
s = (d / 'index.html').read_text(encoding='utf-8')
s = s.replace('<!--MODO-->', '<base href="../">\n<meta name="robots" content="noindex">')
s = re.sub(r'<!--PIXEL-->.*?<!--/PIXEL-->\n', '', s, flags=re.S)
s = s.replace('<body data-modo="captador">', '<body data-modo="corretor">')
(d / 'c' / 'index.html').write_text(s, encoding='utf-8')
print('ok: c/index.html gerado')
