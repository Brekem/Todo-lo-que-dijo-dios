import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:todo_lo_que_dios_dijo/app/providers.dart';
import 'package:todo_lo_que_dios_dijo/core/config/edition.dart';
import 'package:todo_lo_que_dios_dijo/domain/listening/listening_controller.dart';
import 'package:todo_lo_que_dios_dijo/domain/listening/tts_engine.dart';
import 'package:todo_lo_que_dios_dijo/features/audiobook/audiobook_controller.dart';

/// Lector falso: guarda lo que lee. Si [hold] es `true`, cada frase espera
/// a que el test llame a [finish].
class _Tts implements TtsEngine {
  _Tts({this.hold = false});

  final bool hold;
  final spoken = <String>[];
  Completer<void>? _current;

  @override
  Future<void> speak(String text, {VoiceStyle style = VoiceStyle.narrator}) {
    spoken.add(text);
    if (!hold) return Future.value();
    return (_current = Completer<void>()).future;
  }

  Future<void> finish() async {
    final c = _current;
    if (c != null && !c.isCompleted) c.complete();
    for (var i = 0; i < 5; i++) {
      await Future<void>.delayed(Duration.zero);
    }
  }

  @override
  Future<void> stop() async {
    final c = _current;
    if (c != null && !c.isCompleted) c.complete();
  }

  @override
  dynamic noSuchMethod(Invocation invocation) => Future<void>.value();
}

const _library = AudioLibrary(
  title: 'Prueba',
  credit: 'Texto de prueba.',
  books: [
    AudioBook(key: 'a', name: 'Libro A', chapters: ['Uno. Dos.', 'Tres.']),
    AudioBook(key: 'b', name: 'Libro B', chapters: ['Cuatro.']),
  ],
);

Future<ProviderContainer> _container(_Tts tts) async {
  SharedPreferences.setMockInitialValues({});
  final prefs = await SharedPreferences.getInstance();
  final c = ProviderContainer(
    overrides: [
      sharedPreferencesProvider.overrideWithValue(prefs),
      ttsEngineProvider.overrideWithValue(tts),
      audioLibraryProvider.overrideWith((ref) async => _library),
    ],
  );
  addTearDown(c.dispose);
  return c;
}

void main() {
  test('la Biblia Etíope tiene los 88 libros completos, sin versículos', () {
    final library = AudioLibrary.fromJson(
      jsonDecode(File(Edition.audiolibro.contentAsset).readAsStringSync())
          as Map<String, dynamic>,
    );
    expect(library.books.length, 88);
    expect(library.books.first.name, 'Génesis');
    expect(library.books.first.chapters.length, 50);
    expect(library.books.map((b) => b.name), contains('Enoc'));
    expect(library.books.fold<int>(0, (n, b) => n + b.chapters.length), 1702);
    expect(library.credit, contains('Oseas Nahun Montalvo Rogel'));
    expect(Edition.audiolibro.isAudiobook, isTrue);
    expect(Edition.apocrifos.isAudiobook, isFalse);
  });

  test('los trozos no se pasan del largo y no pierden texto', () {
    final text = List.filled(50, 'Esta es una frase de prueba.').join(' ');
    final parts = AudiobookController.pieces(text, max: 100);
    expect(parts.length, greaterThan(1));
    expect(parts.every((p) => p.length <= 100), isTrue);
    expect(parts.join(' '), text);
    expect(AudiobookController.pieces('Sin punto final'), ['Sin punto final']);
  });

  test('lee de corrido todos los capítulos y libros, en orden', () async {
    final tts = _Tts();
    final c = await _container(tts);
    await c.read(audiobookProvider.notifier).play();
    expect(tts.spoken, [
      'Libro A. Capítulo 1.',
      'Uno. Dos.',
      'Libro A. Capítulo 2.',
      'Tres.',
      'Libro B. Capítulo 1.',
      'Cuatro.',
    ]);
    // Al terminar vuelve al principio, en pausa.
    final s = c.read(audiobookProvider);
    expect(s.playing, isFalse);
    expect((s.book, s.chapter), (0, 0));
  });

  test('pausar y seguir retoma donde se quedó; se recuerda al abrir', () async {
    final tts = _Tts(hold: true);
    final c = await _container(tts);
    final audio = c.read(audiobookProvider.notifier);
    unawaited(audio.play());
    await tts.finish(); // título del capítulo
    await tts.finish(); // «Uno. Dos.»
    await tts.finish(); // título del capítulo 2
    await audio.pause();
    expect(c.read(audiobookProvider).chapter, 1);
    expect(c.read(audiobookProvider).playing, isFalse);

    // Al abrir la app otra vez, sigue en el capítulo 2.
    final prefs = c.read(sharedPreferencesProvider);
    expect(prefs.getInt('audiolibro_capitulo'), 1);

    tts.spoken.clear();
    unawaited(audio.play());
    await tts.finish();
    expect(tts.spoken.first, 'Libro A. Capítulo 2.');
    await audio.pause();
  });

  test('escoger un libro o un capítulo empieza a leer ahí', () async {
    final tts = _Tts(hold: true);
    final c = await _container(tts);
    final audio = c.read(audiobookProvider.notifier);
    unawaited(audio.select(1, 0, play: true));
    await Future<void>.delayed(Duration.zero);
    await Future<void>.delayed(Duration.zero);
    expect(tts.spoken.last, 'Libro B. Capítulo 1.');
    unawaited(audio.previousChapter());
    await Future<void>.delayed(Duration.zero);
    await Future<void>.delayed(Duration.zero);
    expect(c.read(audiobookProvider).book, 0);
    expect(c.read(audiobookProvider).chapter, 1);
    await audio.pause();
  });
}
