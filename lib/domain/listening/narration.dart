import '../../core/config/edition.dart';
import '../../data/models/passage.dart';

/// Secciones que se leen en voz alta, en el mismo orden que la pantalla de lectura.
enum NarrationSection {
  intro('Presentación'),
  quote('Lo que dijo Dios'),
  reference('Referencia bíblica'),
  recipient('¿A quién habló Dios?'),
  context('Contexto histórico'),
  situation('¿Qué estaba pasando?'),
  problem('Problema que Dios estaba tratando'),
  explanation('Explicación sencilla'),
  application('Aplicación para hoy'),
  prayer('Oración de liberación');

  const NarrationSection(this._title);
  final String _title;

  String get title => _title.replaceAll('Dios', Edition.current.speaker);
}

/// Un trozo de la lectura: lo lee el narrador o lo dice Dios con su voz.
typedef ReadingPart = ({String text, bool god});

/// Convierte cada palabra de Dios en frases listas para el lector de voz.
abstract final class Narration {
  /// Quién habla, para anunciarlo («Habla el Padre»).
  static String speakerName(Passage p) => switch (p.speaker) {
    'La voz del Padre' => 'el Padre',
    'El Señor' || 'La voz del Señor' => 'el Señor',
    'El Espíritu Santo' => 'el Espíritu Santo',
    'Jesús resucitado' || 'Jesús glorificado' => 'Jesús',
    // «Un ángel», «Los cuatro seres vivientes…» → «un ángel», «los cuatro…».
    final s when _article.hasMatch(s) => s[0].toLowerCase() + s.substring(1),
    final s => s,
  };

  static final _article = RegExp(
    r'^(Un|Una|Uno|El|La|Los|Las|Grandes|Tres|Ángeles) ',
  );

  static final _plural = RegExp(r'^(Los|Las|Grandes|Tres|Ángeles)\b');

  /// Los versículos completos en el orden en que se leen. Los trozos
  /// seguidos del mismo que habla se unen aunque cambie el versículo, para
  /// que la lectura no se corte.
  ///
  /// En los pasajes sobre «la voz de Yavé» todo lo lee el narrador.
  static List<ReadingPart> readingParts(Passage p) {
    final narratorOnly = p.id.startsWith('v-');
    final out = <ReadingPart>[];
    for (final verse in p.verses) {
      for (final part in verse.parts) {
        final god = part.god && !narratorOnly;
        final text = _clean(part.text);
        if (text.isEmpty) continue;
        if (out.isNotEmpty && out.last.god == god) {
          out.last = (text: '${out.last.text} $text', god: god);
        } else {
          out.add((text: text, god: god));
        }
      }
    }
    return out;
  }

  /// Lo que dice el narrador antes de los versículos, o `null` si los
  /// versículos ya empiezan contándolo («Y dijo Dios:»).
  static String? lead(Passage p) {
    if (p.id.startsWith('v-')) {
      return 'Sobre la voz de ${Edition.current.divineName}.';
    }
    final parts = readingParts(p);
    if (parts.isNotEmpty && parts.first.god) {
      final verb = _plural.hasMatch(p.speaker) ? 'Hablan' : 'Habla';
      return 'Escucha. $verb ${speakerName(p)}.';
    }
    return null;
  }

  static List<String> segments(
    Passage p, {
    required int position,
    required int total,
    required String eraTitle,
  }) {
    return [
      for (final section in NarrationSection.values)
        _clean(switch (section) {
          NarrationSection.intro =>
            '${Edition.current.unitName} $position de $total. $eraTitle.',
          NarrationSection.quote => [
            ?lead(p),
            for (final part in readingParts(p)) part.text,
          ].join(' '),
          NarrationSection.reference => '${spokenReference(p.reference)}.',
          NarrationSection.recipient =>
            '${Edition.current.recipientQuestion} A ${p.recipient}.',
          NarrationSection.context =>
            'Contexto histórico. ${p.historicalContext}',
          NarrationSection.situation => '¿Qué estaba pasando? ${p.situation}',
          NarrationSection.problem =>
            '${Edition.current.problemTitle}. ${Edition.current.problemLead} '
                '${p.problems.join(', ')}. ${p.problem}',
          NarrationSection.explanation =>
            'Explicación sencilla. ${p.explanation}',
          NarrationSection.application =>
            'Aplicación para hoy. ${p.application}',
          NarrationSection.prayer => 'Oración de liberación. ${p.prayer}',
        }),
    ];
  }

  static const _books = {
    '1 Samuel': 'Primero de Samuel',
    '2 Samuel': 'Segundo de Samuel',
    '1 Reyes': 'Primero de Reyes',
    '2 Reyes': 'Segundo de Reyes',
    '1 Crónicas': 'Primero de Crónicas',
    '2 Crónicas': 'Segundo de Crónicas',
    '1 Corintios': 'Primera de Corintios',
    '2 Corintios': 'Segunda de Corintios',
    '1 Esdras': 'Primero de Esdras',
    '2 Esdras': 'Segundo de Esdras',
    '1 Meqabyan': 'Primero de Meqabyan',
    '2 Meqabyan': 'Segundo de Meqabyan',
    '3 Meqabyan': 'Tercero de Meqabyan',
    '4 Baruc': 'Cuarto de Baruc',
  };

  static final _ref = RegExp(r'^(.+?)\s+(\d+):(.+)$');
  static final _chapters = RegExp(r'^(.+?)\s+(\d+)(?:-(\d+))?$');

  /// "Génesis 12:1-2" → "Génesis, capítulo 12, versículos 1 al 2".
  static String spokenReference(String reference) {
    final m = _ref.firstMatch(reference);
    if (m == null) {
      // "Enoc 6-11" → "Enoc, capítulos 6 al 11" (libros explicados por
      // capítulos, sin versículos).
      final c = _chapters.firstMatch(reference);
      if (c == null) return reference;
      final book = _books[c[1]!] ?? c[1]!;
      return c[3] == null
          ? '$book, capítulo ${c[2]}'
          : '$book, capítulos ${c[2]} al ${c[3]}';
    }
    final book = _books[m[1]!] ?? m[1]!;
    final verses = m[3]!.replaceAll(' ', '');
    final many = verses.contains('-') || verses.contains(',');
    final spokenVerses = verses.replaceAll('-', ' al ').replaceAll(',', ' y ');
    return '$book, capítulo ${m[2]}, '
        '${many ? 'versículos' : 'versículo'} $spokenVerses';
  }

  /// Quita signos que el lector pronunciaría mal.
  static String _clean(String text) => text
      .replaceAll('«', '')
      .replaceAll('»', '')
      .replaceAll('…', ', ')
      .replaceAll('a. C.', 'antes de Cristo')
      .replaceAll('d. C.', 'después de Cristo')
      .replaceAll(RegExp(r'\bc\. (?=\d)'), 'cerca del año ')
      .replaceAll(RegExp(r'\s+'), ' ')
      .trim();
}
