"""Genera assets/data/content_apocrifos.json: los Libros Apócrifos.

Los 20 libros de la Biblia etíope que no están en la Biblia común, cada uno
con una introducción (tool/apocrifos/libros.py) y, cuando ya están escritas,
sus secciones contadas y explicadas a mano (tool/apocrifos/secciones_*.py).

El texto completo de los libros sale de tool/apocrifos/texto_etiope.json
(«La Biblia Etíope en JSON», de Oseas Nahun Montalvo Rogel; ver
importar_texto.py). Las introducciones y los estudios son propios.

Cada estudio es de capítulos («6-11») o de versículos («6:1-8»), en orden y
sin repetir versículos, y lleva el texto de esos versículos. Lo que todavía no
tiene estudio se lee como «lectura completa» de cada capítulo, así la app lee
los 20 libros enteros. Un libro está completo cuando tiene 40 estudios o más,
o (los libros cortos) cuando sus estudios cubren todos sus versículos.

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
TEXT = json.loads((HERE / 'texto_etiope.json').read_text(encoding='utf-8'))
# Números de versículo de cada capítulo (un texto puede abarcar varios).
VERSES = {k: [[n for a, z, _ in ch for n in range(a, z + 1)] for ch in book]
          for k, book in TEXT.items()}


def verse_texts(key, verses):
    """El texto de esos versículos, como los guarda la app: [número, [[texto, 0]]]."""
    wanted = set(verses)
    out = []
    for c in sorted({c for c, _ in verses}):
        for a, z, text in TEXT[key][c - 1]:
            inside = [(c, n) in wanted for n in range(a, z + 1)]
            assert all(inside) or not any(inside), f'{key} {c}:{a}-{z} se parte en dos estudios'
            if inside[0]:
                out.append([a, [[text, 0]]])
    return out
REF = re.compile(r'^(\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$')
GOAL = 40


def expand(key, ref):
    """«6-11», «6:1-8», «6:9-7:3» → [(6, 1), (6, 2), …] en orden."""
    m = REF.match(ref)
    assert m, f'{key} {ref}: referencia rara'
    c1, v1, x, v2 = m.groups()
    c1 = int(c1)
    chapters = VERSES[key]
    if v1 is None:  # capítulos enteros
        c2 = int(x or c1)
        return [(c, v) for c in range(c1, c2 + 1) for v in chapters[c - 1]]
    v1 = int(v1)
    if v2 is None:  # «6:1-8» o «6:3»
        c2, v2 = c1, int(x or v1)
    else:  # «6:9-7:3»
        c2, v2 = int(x), int(v2)
    out = [(c, v) for c in range(c1, c2 + 1) for v in chapters[c - 1]
           if (c, v) >= (c1, v1) and (c, v) <= (c2, v2)]
    assert out and out[0] == (c1, v1) and out[-1] == (c2, v2), f'{key} {ref}: fuera del libro'
    return out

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

    def s(key, ref, speaker, recipient, quote, situation, problem, explanation, application,
          prayer, cats, topics, problems, people):
        sections[key].append(dict(locals()))

    env = {'libro': libro, 's': s}
    exec(compile((HERE / 'libros.py').read_text(encoding='utf-8'), 'libros.py', 'exec'), env)
    for f in sorted(HERE.glob('secciones_*.py')):
        exec(compile(f.read_text(encoding='utf-8'), f.name, 'exec'), env)

    keys = [b['key'] for b in books]
    assert len(keys) == len(set(keys)) == 20, keys

    passages = []
    order = 0

    def add(pid, era, ref, book, speaker, quote, recipient, people, context, verses, x,
            curated=True):
        nonlocal order
        where = ref
        for field in ('situation', 'problem', 'explanation', 'application', 'prayer'):
            check_text(f'{where} ({field})', x[field])
        assert quote.strip(), f'{where}: cita'
        # La cita de un estudio es propia; la de una lectura es el texto del libro.
        assert not curated or not ARCHAIC.search(quote), f'{where}: cita antigua'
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
            'curated': curated, 'verses': verses, 'fullReference': ref,
        })

    complete = []
    for b in books:
        key, name = b['key'], b['name']
        assert len(VERSES[key]) == b['chapters'], f'{name}: capítulos'
        check_text(f'{name} (resumen)', b['summary'])
        add(f'ap-{key}-0', key, f'{name} · Introducción', name, 'la Biblia Etíope', b['quote'],
            'todo el que quiera conocerlo', [], b['context'], [[0, [[b['summary'], 0]]]], b)
        seen = []
        studies = []
        for x in sections[key]:
            verses = expand(key, x['ref'])
            assert not seen or verses[0] > seen[-1], f'{name} {x["ref"]}: fuera de orden o repite'
            seen.extend(verses)
            studies.append((verses[0], x, verses))
        # Lo que no tiene estudio todavía: un capítulo de lectura completa.
        covered = set(seen)
        for c, ch in enumerate(VERSES[key], 1):
            rest = [(c, v) for v in ch if (c, v) not in covered]
            if rest:
                studies.append((rest[0], None, rest))
        for (c, v), x, verses in sorted(studies, key=lambda t: t[0]):
            if x:
                add(f'ap-{key}-{c}-{v}', key, f'{name} {x["ref"]}', name, x['speaker'],
                    x['quote'], x['recipient'], x['people'], b['context'],
                    verse_texts(key, verses), x)
                continue
            texts = verse_texts(key, verses)
            first, last = verses[0][1], verses[-1][1]
            whole = len(verses) == len(VERSES[key][c - 1])
            ref = f'{name} {c}' if whole else f'{name} {c}:{first}-{last}'
            reading = dict(
                situation=f'Lectura completa de {ref}. Este pasaje todavía no tiene un estudio '
                          'escrito: por ahora puedes leerlo y escucharlo entero.',
                problem=b['problem'], explanation=b['explanation'],
                application=b['application'], prayer=b['prayer'], cats=b['cats'],
                topics=b['topics'], problems=b['problems'])
            quote = texts[0][1][0][0]
            add(f'ap-{key}-{c}-{v}', key, ref, name, 'la Biblia Etíope', quote,
                'los lectores', [], b['context'], texts, reading, curated=False)
        total = sum(len(ch) for ch in VERSES[key])
        if len(sections[key]) >= GOAL or len(seen) == total:
            complete.append(f'{len(sections[key])} de {name}')
        elif sections[key]:
            print(f'  aviso: {name} tiene {len(sections[key])} estudios '
                  f'({len(seen)} de {total} versículos)')

    used = {c for p in passages for c in p['categories']}
    out = {
        'version': CONTENT_VERSION,
        'translation': 'Texto de «La Biblia Etíope en JSON», de Oseas Nahun Montalvo Rogel '
                       '(github.com/Sherlock182/biblia-etiope-json). Introducciones y estudios '
                       'propios en español sencillo.',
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
    print(f'Libros Apócrifos: {len(books)} libros, {len(passages)} pasajes; '
          f'{OUT.stat().st_size // 1024} KB')
    print(f'Completos ({len(complete)}): {", ".join(complete) or "ninguno"}')


if __name__ == '__main__':
    main()
