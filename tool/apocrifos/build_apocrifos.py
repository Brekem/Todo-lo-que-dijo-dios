"""Genera assets/data/content_apocrifos.json: los Libros Apócrifos.

Los 20 libros de la Biblia etíope que no están en la Biblia común, cada uno
con una introducción (tool/apocrifos/libros.py) y, cuando ya están escritas,
sus secciones contadas y explicadas a mano (tool/apocrifos/secciones_*.py).

Todos los textos son propios: resúmenes y paráfrasis en español sencillo, no
una traducción del ge'ez. Las secciones de un libro tienen que cubrir todos
sus capítulos, en orden y sin huecos.

Uso:
  python3 tool/apocrifos/build_apocrifos.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / 'tool'))

from build_content import CATEGORIES, CATEGORIES_BY_ID, CONTENT_VERSION  # noqa: E402

OUT = ROOT / 'assets' / 'data' / 'content_apocrifos.json'

# Palabras antiguas que no queremos en textos escritos para hoy.
ARCHAIC = re.compile(r'\b(?:[Hh]e aquí|[Vv]osotros|[Ee]mpero|[Aa]caec\w*|[Mm]as)\b')

# Las categorías de la app, dichas por los libros apócrifos.
CATEGORY_TEXT = {
    'fe': 'Mártires, viudas valientes y profetas que confiaron en Dios cuando todo parecía perdido.',
    'esperanza': 'El juicio viene, los muertos resucitarán y los justos brillarán para siempre.',
    'justicia': 'Dios ve la opresión de los poderosos y defiende al inocente.',
    'arrepentimiento': 'Oraciones antiguas para volver a Dios, como la de Manasés.',
    'obediencia': 'Sabiduría y consejos para vivir fiel a Dios en lo pequeño.',
    'miedo': 'No teman a los ídolos ni a los reyes: Dios es más fuerte.',
}


def check_text(where, text):
    assert len(text.strip()) > 40, f'{where}: texto muy corto: {text!r}'
    m = ARCHAIC.search(text)
    assert not m, f'{where}: palabra antigua «{m.group(0)}» en «{text[:70]}…»'


def main():
    books = []
    sections = {}

    def libro(key, name, subtitle, chapters, context, quote, summary, situation, problem,
              explanation, application, prayer, cats, topics, problems):
        x = dict(locals())
        books.append(x)
        sections[key] = []

    def s(key, a, b, speaker, recipient, quote, summary, situation, problem, explanation,
          application, prayer, cats, topics, problems, people):
        sections[key].append(dict(locals()))

    env = {'libro': libro, 's': s}
    exec(compile((HERE / 'libros.py').read_text(encoding='utf-8'), 'libros.py', 'exec'), env)
    for f in sorted(HERE.glob('secciones_*.py')):
        exec(compile(f.read_text(encoding='utf-8'), f.name, 'exec'), env)

    keys = [b['key'] for b in books]
    assert len(keys) == len(set(keys)) == 20, keys

    passages = []
    order = 0

    def add(pid, era, ref, book, speaker, quote, recipient, people, context, summary, x):
        nonlocal order
        where = ref
        for field in ('summary', 'situation', 'problem', 'explanation', 'application',
                      'prayer'):
            check_text(f'{where} ({field})', x[field] if field != 'summary' else summary)
        assert quote.strip() and not ARCHAIC.search(quote), f'{where}: cita'
        assert x['prayer'].rstrip().endswith('Amén.'), where
        assert all(c in CATEGORIES_BY_ID for c in x['cats']), (where, x['cats'])
        assert len(x['explanation']) > 150, f'{where}: explicación corta'
        order += 1
        passages.append({
            'id': pid, 'order': order, 'era': era, 'reference': ref, 'book': book,
            'speaker': speaker, 'quote': quote, 'recipient': recipient, 'people': people,
            'historicalContext': context, 'situation': x['situation'],
            'problem': x['problem'], 'explanation': x['explanation'],
            'application': x['application'], 'prayer': x['prayer'],
            'categories': x['cats'], 'topics': x['topics'], 'problems': x['problems'],
            'curated': True, 'verses': [[0, [[summary, 0]]]], 'fullReference': ref,
        })

    explained = 0
    for b in books:
        key, name = b['key'], b['name']
        add(f'ap-{key}-0', key, f'{name} · Introducción', name, 'la Biblia Etíope', b['quote'],
            'todo el que quiera conocerlo', [], b['context'], b['summary'], b)
        expected = 1
        for x in sections[key]:
            a, z = x['a'], x['b']
            assert a == expected, f'{name}: falta el capítulo {expected} antes de {a}'
            assert a <= z <= b['chapters'], f'{name} {a}-{z}'
            expected = z + 1
            ref = f'{name} {a}' if a == z else f'{name} {a}-{z}'
            add(f'ap-{key}-{a}', key, ref, name, x['speaker'], x['quote'], x['recipient'],
                x['people'], b['context'], x['summary'], x)
        if sections[key]:
            assert expected == b['chapters'] + 1, f'{name}: termina en {expected - 1}'
            explained += 1

    used = {c for p in passages for c in p['categories']}
    out = {
        'version': CONTENT_VERSION,
        'translation': 'Resúmenes, paráfrasis y explicaciones propias en español sencillo de los '
                       'libros que la Iglesia Ortodoxa Etíope Tewahedo tiene en su Biblia y que no '
                       'están en la Biblia común. No es una traducción del texto ge\'ez.',
        'eras': [dict(id=b['key'], title=b['name'], subtitle=b['subtitle'],
                      period=f'{b["name"]} 1–{b["chapters"]}' if b['chapters'] > 1
                      else b['name'])
                 for b in books],
        'categories': [dict(id=a, title=t, headline=h.replace('Dios habla', 'Los apócrifos hablan'),
                            description=CATEGORY_TEXT.get(a, d), icon=e, color='FF' + f)
                       for a, t, h, d, e, f in CATEGORIES if a in used],
        'passages': passages,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f'Libros Apócrifos: {len(books)} libros ({explained} explicados por secciones), '
          f'{len(passages)} pasajes; {OUT.stat().st_size // 1024} KB')


if __name__ == '__main__':
    main()
