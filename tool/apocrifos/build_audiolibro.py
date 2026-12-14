"""Genera assets/data/audiolibro_apocrifos.json para la app «Audiolibro Apócrifos».

Solo el texto de los 20 libros, capítulo por capítulo y sin números de
versículo, para leerlo de corrido como un audiolibro. Sale de
tool/apocrifos/texto_etiope.json («La Biblia Etíope en JSON», de Oseas Nahun
Montalvo Rogel).

Uso:
  python3 tool/apocrifos/build_audiolibro.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / 'assets' / 'data' / 'audiolibro_apocrifos.json'

NAMES = {
    'enoc': 'Enoc', 'jubileos': 'Jubileos', '1meqabyan': '1 Meqabyan',
    '2meqabyan': '2 Meqabyan', '3meqabyan': '3 Meqabyan', '4baruc': '4 Baruc',
    '2esdras': '2 Esdras', '1esdras': '1 Esdras', 'tobias': 'Tobías', 'judit': 'Judit',
    'ester': 'Adiciones a Ester', 'sabiduria': 'Sabiduría', 'eclesiastico': 'Eclesiástico',
    'baruc': 'Baruc', 'carta': 'Carta de Jeremías', 'jovenes': 'Cántico de los tres jóvenes',
    'susana': 'Susana', 'bel': 'Bel y el dragón', 'manases': 'Oración de Manasés',
    'salmo151': 'Salmo 151',
}


def main():
    text = json.loads((HERE / 'texto_etiope.json').read_text(encoding='utf-8'))
    assert list(text) == list(NAMES), 'el orden de los libros cambió'
    out = {
        'titulo': 'Audiolibro Apócrifos',
        'credito': 'Texto de «La Biblia Etíope en JSON», de Oseas Nahun Montalvo Rogel '
                   '(github.com/Sherlock182/biblia-etiope-json).',
        'libros': [
            {'clave': k, 'nombre': NAMES[k],
             'capitulos': [' '.join(t for _, _, t in ch) for ch in text[k]]}
            for k in NAMES
        ],
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    chapters = sum(len(b['capitulos']) for b in out['libros'])
    print(f'Audiolibro: {len(NAMES)} libros, {chapters} capítulos; {OUT.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
