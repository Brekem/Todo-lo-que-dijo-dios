import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../app/providers.dart';
import '../../core/config/edition.dart';
import '../../domain/listening/listening_background.dart';
import '../../domain/listening/listening_controller.dart';

/// Un libro del audiolibro: su texto completo, capítulo por capítulo.
@immutable
class AudioBook {
  const AudioBook({
    required this.key,
    required this.name,
    required this.chapters,
  });

  factory AudioBook.fromJson(Map<String, dynamic> json) => AudioBook(
    key: json['clave'] as String,
    name: json['nombre'] as String,
    chapters: (json['capitulos'] as List<dynamic>).cast<String>(),
  );

  final String key;
  final String name;
  final List<String> chapters;
}

/// Todos los libros del audiolibro.
@immutable
class AudioLibrary {
  const AudioLibrary({
    required this.title,
    required this.credit,
    required this.books,
  });

  factory AudioLibrary.fromJson(Map<String, dynamic> json) => AudioLibrary(
    title: json['titulo'] as String,
    credit: json['credito'] as String,
    books: [
      for (final b in json['libros'] as List<dynamic>)
        AudioBook.fromJson(b as Map<String, dynamic>),
    ],
  );

  final String title;
  final String credit;
  final List<AudioBook> books;
}

final audioLibraryProvider = FutureProvider<AudioLibrary>((ref) async {
  final raw = await rootBundle.loadString(Edition.current.contentAsset);
  return AudioLibrary.fromJson(jsonDecode(raw) as Map<String, dynamic>);
});

/// Dónde va la lectura: libro, capítulo y trozo del capítulo.
@immutable
class AudiobookState {
  const AudiobookState({
    this.book = 0,
    this.chapter = 0,
    this.piece = 0,
    this.playing = false,
    this.rate = 1,
  });

  final int book;
  final int chapter;
  final int piece;
  final bool playing;

  /// Velocidad de lectura (1 = normal).
  final double rate;

  AudiobookState copyWith({
    int? book,
    int? chapter,
    int? piece,
    bool? playing,
    double? rate,
  }) => AudiobookState(
    book: book ?? this.book,
    chapter: chapter ?? this.chapter,
    piece: piece ?? this.piece,
    playing: playing ?? this.playing,
    rate: rate ?? this.rate,
  );
}

/// Lee los libros de corrido, capítulo tras capítulo, como un audiolibro.
class AudiobookController extends Notifier<AudiobookState> {
  static const _bookKey = 'audiolibro_libro';
  static const _chapterKey = 'audiolibro_capitulo';
  static const _pieceKey = 'audiolibro_trozo';
  static const _rateKey = 'audiolibro_velocidad';

  /// Velocidades que se pueden escoger.
  static const rates = [0.8, 1.0, 1.2, 1.5];

  /// Cada lectura en curso tiene un número; al pausar o saltar cambia y la
  /// lectura vieja se detiene sola.
  int _run = 0;

  @override
  AudiobookState build() {
    final prefs = ref.read(sharedPreferencesProvider);
    return AudiobookState(
      book: prefs.getInt(_bookKey) ?? 0,
      chapter: prefs.getInt(_chapterKey) ?? 0,
      piece: prefs.getInt(_pieceKey) ?? 0,
      rate: prefs.getDouble(_rateKey) ?? 1,
    );
  }

  /// Parte un capítulo en trozos de unas pocas frases, para poder pausar y
  /// seguir casi donde se quedó.
  static List<String> pieces(String text, {int max = 400}) {
    final sentences = RegExp(r'[^.!?;:]+[.!?;:]+["»)]*\s*|[^.!?;:]+$')
        .allMatches(text)
        .map((m) => m.group(0)!.trim())
        .where((s) => s.isNotEmpty);
    final out = <String>[];
    var current = '';
    for (final s in sentences) {
      if (current.isNotEmpty && current.length + s.length + 1 > max) {
        out.add(current);
        current = s;
      } else {
        current = current.isEmpty ? s : '$current $s';
      }
    }
    if (current.isNotEmpty) out.add(current);
    return out;
  }

  Future<void> _save() async {
    final prefs = ref.read(sharedPreferencesProvider);
    await prefs.setInt(_bookKey, state.book);
    await prefs.setInt(_chapterKey, state.chapter);
    await prefs.setInt(_pieceKey, state.piece);
  }

  Future<void> play() async {
    if (state.playing) return;
    state = state.copyWith(playing: true);
    final run = ++_run;
    try {
      await _read(run);
    } catch (e) {
      debugPrint('Audiolibro: $e');
      if (run == _run) state = state.copyWith(playing: false);
    }
  }

  Future<void> _read(int run) async {
    final library = await ref.read(audioLibraryProvider.future);
    final engine = ref.read(ttsEngineProvider);
    await engine.setRate(state.rate);
    while (run == _run) {
      final book = library.books[state.book];
      final parts = pieces(book.chapters[state.chapter]);
      if (state.piece == 0) {
        await engine.speak('${book.name}. Capítulo ${state.chapter + 1}.');
      }
      for (var i = state.piece; i < parts.length; i++) {
        if (run != _run) return;
        await engine.speak(parts[i]);
        if (run != _run) return;
        state = state.copyWith(piece: i + 1);
        unawaited(_save());
      }
      if (run != _run) return;
      // Siguiente capítulo, o el siguiente libro.
      if (state.chapter + 1 < book.chapters.length) {
        state = state.copyWith(chapter: state.chapter + 1, piece: 0);
      } else if (state.book + 1 < library.books.length) {
        state = state.copyWith(book: state.book + 1, chapter: 0, piece: 0);
      } else {
        state = state.copyWith(book: 0, chapter: 0, piece: 0, playing: false);
        await _save();
        return;
      }
      await _save();
    }
  }

  Future<void> pause() async {
    _run++;
    state = state.copyWith(playing: false);
    await ref.read(ttsEngineProvider).stop();
    await _save();
  }

  /// Empieza a leer en ese libro y capítulo.
  Future<void> select(int book, int chapter, {bool? play}) async {
    final keepPlaying = play ?? state.playing;
    _run++;
    await ref.read(ttsEngineProvider).stop();
    state = state.copyWith(
      book: book,
      chapter: chapter,
      piece: 0,
      playing: false,
    );
    await _save();
    if (keepPlaying) await this.play();
  }

  Future<void> nextChapter() async {
    final library = await ref.read(audioLibraryProvider.future);
    final book = library.books[state.book];
    if (state.chapter + 1 < book.chapters.length) {
      await select(state.book, state.chapter + 1);
    } else if (state.book + 1 < library.books.length) {
      await select(state.book + 1, 0);
    }
  }

  Future<void> previousChapter() async {
    final library = await ref.read(audioLibraryProvider.future);
    if (state.piece > 2) {
      // Como en un reproductor: primero vuelve al principio del capítulo.
      await select(state.book, state.chapter);
    } else if (state.chapter > 0) {
      await select(state.book, state.chapter - 1);
    } else if (state.book > 0) {
      final previous = library.books[state.book - 1];
      await select(state.book - 1, previous.chapters.length - 1);
    } else {
      await select(0, 0);
    }
  }

  /// Pasa a la siguiente velocidad de [rates].
  Future<void> nextRate() async {
    final i = rates.indexOf(state.rate);
    final rate = rates[(i + 1) % rates.length];
    state = state.copyWith(rate: rate);
    await ref.read(sharedPreferencesProvider).setDouble(_rateKey, rate);
    await ref.read(ttsEngineProvider).setRate(rate);
  }
}

final audiobookProvider = NotifierProvider<AudiobookController, AudiobookState>(
  AudiobookController.new,
);

/// La notificación y la pantalla de bloqueo controlan el audiolibro, y la
/// lectura sigue con la pantalla apagada.
final audiobookBackgroundProvider = Provider<void>((ref) {
  final audio = ref.watch(backgroundAudioProvider);
  if (audio == null) return;
  final controller = ref.read(audiobookProvider.notifier);
  var shown = false;
  audio.attach((
    play: controller.play,
    pause: controller.pause,
    next: controller.nextChapter,
    previous: controller.previousChapter,
    stop: () async {
      await controller.pause();
      shown = false;
      await audio.hide();
    },
  ));
  ref.listen(audiobookProvider, (previous, s) {
    final library = ref.read(audioLibraryProvider).value;
    if (library == null) return;
    if (!s.playing && !shown) return;
    if (previous != null &&
        previous.playing == s.playing &&
        previous.book == s.book &&
        previous.chapter == s.chapter) {
      return;
    }
    shown = true;
    final book = library.books[s.book];
    audio.show(
      playing: s.playing,
      title: book.name,
      subtitle: 'Capítulo ${s.chapter + 1} de ${book.chapters.length}',
    );
  });
});
