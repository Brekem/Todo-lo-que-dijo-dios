"""Copia a tool/apocrifos/texto_etiope.json el texto de los 20 libros.

Fuente: «La Biblia Etíope en JSON» de Oseas Nahun Montalvo Rogel
(https://github.com/Sherlock182/biblia-etiope-json). Se toman solo los libros
de la Biblia etíope que no están en la Biblia común, y se arreglan algunos
errores de copia (palabras partidas como «d e», la marca «GRAMO» de las
variantes griegas y letras sueltas antes de un signo).

Uso:
  python3 tool/apocrifos/importar_texto.py /ruta/a/biblia-etiope.json
"""
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'texto_etiope.json'

BOOKS = {
    'Enoc': 'enoc', 'Jubileos': 'jubileos', '1 Meqabyan': '1meqabyan',
    '2 Meqabyan': '2meqabyan', '3 Meqabyan': '3meqabyan', '4 Baruc': '4baruc',
    '2 Esdras (Ezra Sutuel)': '2esdras', '1 Esdras (Ezra Kali)': '1esdras',
    'Tobías': 'tobias', 'Judit': 'judit', 'Adiciones a Ester': 'ester',
    'Sabiduría de Salomón': 'sabiduria', 'Eclesiástico (Sirácides)': 'eclesiastico',
    'Baruc': 'baruc', 'Carta de Jeremías': 'carta',
    'Cántico de los tres jóvenes': 'jovenes', 'Susana': 'susana',
    'Bel y el dragón': 'bel', 'Oración de Manasés': 'manases', 'Salmo 151': 'salmo151',
}


def clean(t):
    t = re.sub(r'\s*\bGRAMO\b\s*', ' ', t)
    t = re.sub(r'\bd e\b', 'de', t)
    t = re.sub(r' (?![yaoeuYAOEU]\b)[a-zñ](?=[.,;:])', '', t)
    t = re.sub(r'([.!?]) mi$', r'\1', t)
    return re.sub(r'\s+', ' ', t).strip()


def main(src):
    bible = json.loads(Path(src).read_text(encoding='utf-8'))
    out = {}
    for book in bible['libros']:
        key = BOOKS.get(book['nombre'])
        if not key:
            continue
        out[key] = [
            [[v['versiculo'], v.get('hasta', v['versiculo']), clean(v['texto'])]
             for v in ch['versiculos']]
            for ch in book['capitulos']
        ]
    assert len(out) == len(BOOKS), sorted(set(BOOKS.values()) - set(out))
    lines = [f'  "{k}": {json.dumps(out[k], ensure_ascii=False, separators=(",", ":"))}'
             for k in BOOKS.values()]
    OUT.write_text('{\n' + ',\n'.join(lines) + '\n}\n', encoding='utf-8')
    print(f'{OUT.name}: {sum(len(c) for b in out.values() for c in b)} versículos; '
          f'{OUT.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main(sys.argv[1])
