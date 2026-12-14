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

/// "Enoc 6-11" → (6, 11); "Enoc 12" → (12, 12).
(int, int) chapters(String reference) {
  final m = RegExp(r' (\d+)(?:-(\d+))?$').firstMatch(reference)!;
  final a = int.parse(m.group(1)!);
  return (a, int.parse(m.group(2) ?? m.group(1)!));
}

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

  test('Enoc está explicado completo, del capítulo 1 al 108, sin huecos', () {
    final enoc = apo.byEra('enoc').skip(1).toList();
    expect(enoc, isNotEmpty);
    var next = 1;
    for (final p in enoc) {
      final (a, b) = chapters(p.reference);
      expect(a, next, reason: p.reference);
      next = b + 1;
    }
    expect(next, 109);
  });

  test('cada sección está escrita y explicada a mano', () {
    final archaic = RegExp(r'\b(he aquí|vosotros|empero|mas)\b');
    for (final p in apo.passages) {
      expect(p.curated, isTrue, reason: p.id);
      expect(p.quote, isNotEmpty, reason: p.id);
      expect(p.verses.single.text.length, greaterThan(100), reason: p.id);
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

  test('Enoc 1-5 recuerda que Judas cita a Enoc', () {
    final p = apo.passages.firstWhere((p) => p.reference == 'Enoc 1-5');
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
