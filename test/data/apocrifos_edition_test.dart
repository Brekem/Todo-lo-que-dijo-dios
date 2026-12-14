import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:todo_lo_que_dios_dijo/core/config/edition.dart';
import 'package:todo_lo_que_dios_dijo/core/theme/app_palette.dart';
import 'package:todo_lo_que_dios_dijo/data/models/content_bundle.dart';
import 'package:todo_lo_que_dios_dijo/domain/listening/narration.dart';

ContentBundle loadApocrifos() => ContentBundle.fromJson(
  jsonDecode(File(Edition.apocrifos.contentAsset).readAsStringSync())
      as Map<String, dynamic>,
);

/// El texto completo de los 20 libros, tal como lo guarda el proyecto.
final Map<String, dynamic> texto = jsonDecode(
  File('tool/apocrifos/texto_etiope.json').readAsStringSync(),
) as Map<String, dynamic>;

void main() {
  final apo = loadApocrifos();

  test('los 20 libros de la Biblia etíope que no están en la Biblia común', () {
    expect(apo.eras.map((e) => e.title), [
      'Enoc',
      'Jubileos',
      '1 Meqabyan',
      '2 Meqabyan',
      '3 Meqabyan',
      '4 Baruc',
      '2 Esdras',
      '1 Esdras',
      'Tobías',
      'Judit',
      'Adiciones a Ester',
      'Sabiduría',
      'Eclesiástico',
      'Baruc',
      'Carta de Jeremías',
      'Cántico de los tres jóvenes',
      'Susana',
      'Bel y el dragón',
      'Oración de Manasés',
      'Salmo 151',
    ]);
    for (final era in apo.eras) {
      final passages = apo.byEra(era.id);
      expect(passages.first.reference, '${era.title} · Introducción');
    }
    for (var i = 0; i < apo.passages.length; i++) {
      expect(apo.passages[i].order, i + 1);
    }
  });

  test('los 20 libros se leen completos, cada versículo una sola vez', () {
    for (final era in apo.eras) {
      // Todos los textos del libro, en orden.
      final expected = <String>[
        for (final ch in texto[era.id] as List)
          for (final v in ch as List) (v as List)[2] as String,
      ];
      final seen = [
        for (final p in apo.byEra(era.id).skip(1))
          for (final v in p.verses) v.text,
      ];
      expect(seen, expected, reason: era.title);
    }
  });

  test('Enoc tiene 40 estudios o más, escritos a mano', () {
    final studies = apo.byEra('enoc').skip(1).where((p) => p.curated);
    expect(studies.length, greaterThanOrEqualTo(40));
    expect(apo.byEra('enoc').skip(1).every((p) => p.curated), isTrue);
  });

  test('lo que aún no tiene estudio se lee como lectura completa', () {
    final jubileos = apo.byEra('jubileos').skip(1).toList();
    expect(jubileos.first.curated, isFalse);
    expect(
      jubileos.first.situation,
      startsWith('Lectura completa de Jubileos 1'),
    );
  });

  test('cada estudio está escrito y explicado a mano', () {
    final archaic = RegExp(r'\b(he aquí|vosotros|empero|mas)\b');
    for (final p in apo.passages) {
      expect(p.quote, isNotEmpty, reason: p.id);
      expect(p.verses.first.text.length, greaterThan(20), reason: p.id);
      expect(p.explanation.length, greaterThan(150), reason: p.id);
      expect(p.prayer.trim(), endsWith('Amén.'), reason: p.id);
      expect(
        archaic.hasMatch(p.explanation.toLowerCase()),
        isFalse,
        reason: p.id,
      );
      // Nada se lee con la voz de Dios: son libros que se explican.
      expect(p.verses.expand((v) => v.parts).any((x) => x.god), isFalse);
    }
    for (final c in apo.categories) {
      expect(apo.byCategory(c.id), isNotEmpty, reason: c.id);
    }
  });

  test('Enoc 1 recuerda que Judas cita a Enoc', () {
    final p = apo.passages.firstWhere((p) => p.reference == 'Enoc 1');
    expect(p.verses.length, 9);
    expect(p.verses.last.text, contains('santos'));
    expect(p.explanation, contains('Judas 14-15'));
  });

  test('las referencias por capítulos se leen en voz alta', () {
    expect(Narration.spokenReference('Enoc 6-11'), 'Enoc, capítulos 6 al 11');
    expect(Narration.spokenReference('Enoc 12'), 'Enoc, capítulo 12');
    expect(
      Narration.spokenReference('1 Meqabyan 1-5'),
      'Primero de Meqabyan, capítulos 1 al 5',
    );
    expect(Narration.spokenReference('Génesis 12:1-2'), contains('versículos'));
  });

  test('la edición Libros Apócrifos es pergamino, vino tinto y dorado', () {
    for (final p in [AppPalette.apocrifosLight, AppPalette.apocrifosDark]) {
      expect(p.gold.r, greaterThan(p.gold.b));
      expect(p.blue.r, greaterThan(p.blue.b));
    }
    expect(Edition.apocrifos.light, AppPalette.apocrifosLight);
    expect(Edition.apocrifos.title, 'Los Libros\nApócrifos');
    expect(Edition.apocrifos.recipientQuestion, '¿A quién se dirige?');
    expect(Edition.yave.recipientQuestion, '¿A quién habló Dios?');
    expect(Edition.apocrifos.syncsContent, isFalse);
    expect(Edition.apocrifos.hasFullBible, isFalse);
  });
}
