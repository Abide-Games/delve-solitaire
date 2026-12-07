"""Builds ../index.html from game.html and the files in assets/.

game.html is the whole game (markup, styles and script) with an <!--ASSETS--> marker where the pictures and
sounds go. This script packs them into one line of script and writes a single self-contained page.
Run it from this folder:  python3 build.py
"""
import base64, json, re

def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()

sprites = json.load(open('assets/sprites.json'))
img = {k: [v['u'], v['w'], v['h']] for k, v in sprites.items()}
SND = {
    'p1': 'card-place-1', 'p2': 'card-place-2', 'p3': 'card-place-3', 'p4': 'card-place-4',
    'sl1': 'card-slide-1', 'sl2': 'card-slide-2', 'sl3': 'card-slide-3', 'sl5': 'card-slide-5', 'fan': 'card-fan-1',
    'm_boss': 'music-battle-danse-macabre-hit', 'm_final': 'music-battle-der-kleber', 'm_horn': 'music-battle-war-horn',
    'm_fanfare': 'km-discovery-hit', 'm_win': 'music-victory-fanfare-for-space', 'm_fall': 'km-darkness-speaks',
}
snd = {k: b64('assets/snd/' + f + '.ogg') for k, f in SND.items()}
bgm = {k: b64('assets/bgm/' + k + '.mp3') for k in ('b_camp', 'b_z0', 'b_z1', 'b_z2', 'b_z3')}
line = '<script>window.__SH=' + json.dumps({'img': img, 'snd': snd, 'bgm': bgm}, separators=(',', ':')) + ';</script>'

src = open('game.html').read()
assert src.count('<!--ASSETS-->') == 1
page = src.replace('<!--ASSETS-->', line)
m = re.match(r'(.*?</style>)(.*)$', page, re.S)
out = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
       '<meta name="theme-color" content="#120e0c">\n' + m.group(1) + '\n</head>\n<body>' + m.group(2) + '\n</body>\n</html>\n')
open('../index.html', 'w').write(out)
print('built index.html,', len(out), 'characters')
