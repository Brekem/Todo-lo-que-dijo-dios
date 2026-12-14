import 'package:flutter/services.dart' show appFlavor;

import '../theme/app_palette.dart';

/// Ediciones de la app. Cada una se instala como una app aparte (sabor de
/// Android): `flutter build apk --flavor yave`, `--flavor jehova` o
/// `--flavor jesus`, `--flavor apocalipsis`, `--flavor promesas` o
/// `--flavor boricua`.
enum Edition {
  /// Todas las palabras, de Génesis a Apocalipsis, con el nombre «Yavé».
  yave(
    appName: 'Todo lo que Dios Dijo',
    divineName: 'Yavé',
    contentAsset: 'assets/data/content.json',
    span: 'de Génesis a Apocalipsis',
    milestones: 'Génesis · Profetas · Evangelios · Apocalipsis',
    light: AppPalette.light,
    dark: AppPalette.dark,
  ),

  /// Solo el Antiguo Testamento, con el nombre «Jehová», en azul y blanco.
  jehova(
    appName: 'Todo lo que Jehová Dijo',
    divineName: 'Jehová',
    contentAsset: 'assets/data/content_jehova.json',
    span: 'de Génesis a Malaquías',
    milestones: 'Génesis · Moisés · Profetas · Malaquías',
    light: AppPalette.jehovaLight,
    dark: AppPalette.jehovaDark,
  ),

  /// Todas las palabras de Jesús, de Mateo a Apocalipsis, en dorado y verde.
  jesus(
    appName: 'Todo lo que Jesús Dijo',
    divineName: 'Jesús',
    speaker: 'Jesús',
    contentAsset: 'assets/data/content_jesus.json',
    span: 'de Mateo a Apocalipsis',
    start: 'Mateo',
    milestones: 'Mateo · Marcos · Lucas · Juan · Apocalipsis',
    divineSample: 'Yo soy el camino, y la verdad, y la vida.',
    narratorSample: 'En el principio era el Verbo, y el Verbo era con Dios.',
    readAloud:
        'Yo soy el buen pastor: el buen pastor su vida da por las ovejas. '
        'Venid a mí todos los que estáis trabajados y cargados, y yo os '
        'haré descansar.',
    light: AppPalette.jesusLight,
    dark: AppPalette.jesusDark,
  ),

  /// El libro completo del Apocalipsis, visión por visión, en púrpura y
  /// dorado. Juan narra; Jesús, Dios y los ángeles hablan con la voz de Dios.
  apocalipsis(
    appName: 'Las Profecías del Apocalipsis',
    divineName: 'Dios',
    headline: 'Las profecías del\nApocalipsis',
    contentAsset: 'assets/data/content_apocalipsis.json',
    span: 'de Apocalipsis 1 a 22',
    start: 'Apocalipsis 1',
    milestones: 'Iglesias · Sellos · Trompetas · Copas · Cielo nuevo',
    divineSample: 'He aquí, yo hago nuevas todas las cosas.',
    narratorSample:
        'Y yo Juan vi la santa ciudad, Jerusalén nueva, que descendía del '
        'cielo.',
    readAloud:
        'Y limpiará Dios toda lágrima de los ojos de ellos; y la muerte no '
        'será más; y no habrá más llanto, ni clamor, ni dolor. He aquí, yo '
        'hago nuevas todas las cosas.',
    light: AppPalette.apocalipsisLight,
    dark: AppPalette.apocalipsisDark,
  ),

  /// Las promesas de Dios, de Génesis a Apocalipsis, en celeste y dorado.
  promesas(
    appName: 'Promesas de la Biblia',
    divineName: 'Yavé',
    headline: 'Promesas de\nla Biblia',
    contentAsset: 'assets/data/content_promesas.json',
    span: 'de Génesis a Apocalipsis',
    milestones: 'Abraham · Salmos · Profetas · Jesús · Cielo nuevo',
    divineSample:
        'No temas, que yo soy contigo; no desmayes, que yo soy tu Dios.',
    light: AppPalette.promesasLight,
    dark: AppPalette.promesasDark,
  ),

  /// La Biblia completa para Puerto Rico: texto RV1909, paráfrasis y
  /// explicaciones en español boricua, Escuela Bíblica y asistente.
  boricua(
    appName: 'Biblia Boricua',
    divineName: 'Jehová',
    headline: 'Biblia\nBoricua',
    contentAsset: 'assets/data/content_boricua.json',
    span: 'de Génesis a Apocalipsis',
    milestones: 'Biblia · Estudios · Escuela Bíblica · Asistente',
    divineSample: 'No tengas miedo, que yo estoy contigo.',
    narratorSample:
        'En el principio Dios creó los cielos y la tierra. Bienvenido a la '
        'Biblia Boricua.',
    readAloud:
        'El Señor es mi pastor; tengo todo lo que necesito. Me deja descansar '
        'en pastos verdes y me lleva a aguas tranquilas. Me renueva las '
        'fuerzas.',
    light: AppPalette.boricuaLight,
    dark: AppPalette.boricuaDark,
  ),

  /// Los libros de la Biblia etíope que no están en la Biblia común (Enoc,
  /// Jubileos, Meqabyan y los deuterocanónicos), explicados sección por
  /// sección, en pergamino y dorado.
  apocrifos(
    appName: 'Los Libros Apócrifos',
    divineName: 'Dios',
    speaker: 'la Biblia Etíope',
    headline: 'Los Libros\nApócrifos',
    contentAsset: 'assets/data/content_apocrifos.json',
    span: 'de Enoc al Salmo 151',
    start: 'Enoc',
    milestones: 'Enoc · Jubileos · Meqabyan · Sabiduría · Salmo 151',
    narratorSample:
        'Estos son los libros que la Iglesia etíope guarda en su Biblia. '
        'Bienvenido a los Libros Apócrifos.',
    readAloud:
        'Toda sabiduría viene del Señor y está con él para siempre. El temor '
        'del Señor es gloria y alegría, y corona de júbilo.',
    recipientQuestion: '¿A quién se dirige?',
    problemTitle: 'Lo que trata este pasaje',
    problemLead: 'Lo que este pasaje confronta:',
    talksAbout: 'Los apócrifos hablan sobre…',
    welcomeLine:
        'Conoce los libros de la Biblia etíope que no están en la Biblia '
        'común: qué son, qué cuentan y cómo leerlos a la luz de la Escritura.',
    journeyTitle: 'Recorrido de los\nLibros Apócrifos',
    journeyLine: 'Recorre los 20 libros, sección por sección. ',
    listenTitle: 'Escuchar los\nLibros Apócrifos',
    unitName: 'Sección',
    light: AppPalette.apocrifosLight,
    dark: AppPalette.apocrifosDark,
  ),

  /// Audiolibro: los mismos 20 libros, leídos completos de corrido, sin
  /// versículos ni estudios. Una app liviana de una sola pantalla.
  audiolibro(
    appName: 'Audiolibro Apócrifos',
    divineName: 'Dios',
    speaker: 'la Biblia Etíope',
    headline: 'Audiolibro\nApócrifos',
    contentAsset: 'assets/data/audiolibro_apocrifos.json',
    span: 'de Enoc al Salmo 151',
    start: 'Enoc',
    milestones: 'Enoc · Jubileos · Meqabyan · Sabiduría · Salmo 151',
    light: AppPalette.apocrifosLight,
    dark: AppPalette.apocrifosDark,
  );

  const Edition({
    required this.appName,
    required this.divineName,
    required this.contentAsset,
    required this.span,
    required this.milestones,
    required this.light,
    required this.dark,
    this.speaker = 'Dios',
    this.start = 'Génesis',
    this.divineSample,
    this.narratorSample = 'En el principio creó Dios los cielos y la tierra.',
    this.readAloud,
    this.headline,
    this._recipientQuestion,
    this._problemTitle,
    this._problemLead,
    this._talksAbout,
    this._welcomeLine,
    this._journeyTitle,
    this._journeyLine,
    this._listenTitle,
    this.unitName = 'Palabra',
  });

  final String? _recipientQuestion;
  final String? _problemTitle;
  final String? _problemLead;
  final String? _talksAbout;
  final String? _welcomeLine;
  final String? _journeyTitle;
  final String? _journeyLine;
  final String? _listenTitle;

  /// Cómo se llama cada pasaje al narrarlo («Palabra 3 de 40»).
  final String unitName;

  /// «¿A quién habló Dios?» en la ficha de cada pasaje.
  String get recipientQuestion =>
      _recipientQuestion ?? '¿A quién habló $speaker?';

  /// Título del bloque del problema («Problema que Dios estaba tratando»).
  String get problemTitle =>
      _problemTitle ?? 'Problema que $speaker estaba tratando';

  /// Frase antes de la lista de problemas («Dios estaba corrigiendo:»).
  String get problemLead => _problemLead ?? '$speaker estaba corrigiendo:';

  /// Encabezado de las categorías en el inicio («Dios habla sobre…»).
  String get talksAbout => _talksAbout ?? '$speaker habla sobre…';

  /// Frase de la bienvenida.
  String get welcomeLine =>
      _welcomeLine ??
      'Explora cada palabra pronunciada por $speaker y descubre su significado para tu vida.';

  /// Título del recorrido.
  String get journeyTitle =>
      _journeyTitle ?? 'Recorrido de la\nVoz de $speaker';

  /// Frase bajo el título del recorrido.
  String get journeyLine =>
      _journeyLine ??
      'Recorre toda la Biblia viendo únicamente cuándo $speaker habló. ';

  /// Título de la pantalla de escuchar.
  String get listenTitle => _listenTitle ?? 'Escuchar la\nVoz de $speaker';

  final String appName;

  /// El nombre de Dios que usa esta edición.
  final String divineName;

  /// Quién habla en las palabras de esta edición («Dios», «Jesús»), para
  /// los textos de la app.
  final String speaker;

  /// El libro donde empieza el recorrido.
  final String start;

  final String? divineSample;

  /// Frase para probar la voz del narrador.
  final String narratorSample;

  final String? readAloud;

  final String? headline;

  /// Título grande de la bienvenida («Todo lo que\nDios dijo»).
  String get title => headline ?? 'Todo lo que\n$speaker dijo';

  /// Frase para probar la voz de Dios (o de Jesús).
  String get divineSampleText => divineSample ?? 'Yo soy $divineName tu Dios.';

  /// Texto que el usuario lee en voz alta para medir el tono de su voz.
  String get readAloudText =>
      readAloud ??
      '$divineName es mi pastor; nada me faltará. En lugares de delicados '
          'pastos me hará yacer; junto a aguas de reposo me pastoreará. '
          'Confortará mi alma.';

  /// Contenido empaquetado en la app.
  final String contentAsset;

  /// Desde dónde hasta dónde va el recorrido («de Génesis a Malaquías»).
  final String span;

  /// Hitos del recorrido para la bienvenida.
  final String milestones;

  final AppPalette light;
  final AppPalette dark;

  /// La Biblia completa, la Escuela Bíblica, el asistente y los planes de
  /// lectura (solo la Biblia Boricua).
  bool get hasFullBible => this == boricua;

  /// El audiolibro: una sola pantalla que lee los libros de corrido.
  bool get isAudiobook => this == audiolibro;

  /// Solo la edición completa recibe actualizaciones del contenido por
  /// internet (traen todas las palabras con «Yavé»).
  bool get syncsContent => this == yave;

  /// La edición de esta app, según el sabor con que se compiló.
  static final Edition current = switch (appFlavor) {
    'jehova' => jehova,
    'jesus' => jesus,
    'apocalipsis' => apocalipsis,
    'promesas' => promesas,
    'boricua' => boricua,
    'apocrifos' => apocrifos,
    'audiolibro' => audiolibro,
    _ => yave,
  };
}
