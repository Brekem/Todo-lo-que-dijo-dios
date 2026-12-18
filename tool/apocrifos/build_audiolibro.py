"""Genera assets/data/audiolibro_etiope.json para la app «Biblia Etíope».

El canon etíope completo (88 libros), capítulo por capítulo y sin números de
versículo, para leerlo de corrido como un audiolibro. Sale de «La Biblia
Etíope en JSON», de Oseas Nahun Montalvo Rogel
(https://github.com/Sherlock182/biblia-etiope-json), con los mismos arreglos
de copia que importar_texto.py.

Uso:
  python3 tool/apocrifos/build_audiolibro.py /ruta/a/biblia-etiope.json
"""
import json
import sys
from pathlib import Path

from importar_texto import clean

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / 'assets' / 'data' / 'audiolibro_etiope.json'

SHORT = {
    '1 Esdras (Ezra Kali)': '1 Esdras', '2 Esdras (Ezra Sutuel)': '2 Esdras',
    'Eclesiástico (Sirácides)': 'Eclesiástico', 'Sabiduría de Salomón': 'Sabiduría',
}


def main(src):
    books = json.loads(Path(src).read_text(encoding='utf-8'))['libros']
    out = {
        'titulo': 'Biblia Etíope',
        'credito': 'Texto de «La Biblia Etíope en JSON», desarrollado por el Ingeniero '
                   'Oseas Nahun Montalvo Rogel (github.com/Sherlock182/biblia-etiope-json). '
                   'Es el mismo texto de su app Biblioteca Digital, con errores de '
                   'traducción corregidos y 1, 2 y 3 Meqabyan traducidos de nuevo desde '
                   'el original. Gracias, Ingeniero Montalvo.',
        'libros': [
            {'clave': f'l{i + 1}', 'nombre': SHORT.get(b['nombre'], b['nombre']),
             'capitulos': [' '.join(clean(v['texto']) for v in ch['versiculos'])
                           for ch in b['capitulos']]}
            for i, b in enumerate(books)
        ],
    }
    assert len(out['libros']) == 88, len(out['libros'])
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    chapters = sum(len(b['capitulos']) for b in out['libros'])
    print(f'Biblia Etíope: {len(books)} libros, {chapters} capítulos; {OUT.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main(sys.argv[1])
