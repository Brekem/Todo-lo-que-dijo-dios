import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/config/edition.dart';
import 'audiobook_controller.dart';

/// La única pantalla del audiolibro: lo que suena y la lista de libros.
class AudiobookScreen extends ConsumerWidget {
  const AudiobookScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final library = ref.watch(audioLibraryProvider);
    return Scaffold(
      body: SafeArea(
        child: library.when(
          loading: () => const Center(child: CircularProgressIndicator()),
          error: (e, _) =>
              Center(child: Text('No se pudieron abrir los libros: $e')),
          data: (library) => _Body(library: library),
        ),
      ),
    );
  }
}

class _Body extends ConsumerWidget {
  const _Body({required this.library});

  final AudioLibrary library;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    return CustomScrollView(
      slivers: [
        SliverPadding(
          padding: const EdgeInsets.fromLTRB(24, 28, 24, 8),
          sliver: SliverToBoxAdapter(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  Edition.current.title,
                  style: theme.textTheme.displaySmall,
                ),
                const SizedBox(height: 10),
                Text(
                  'La Biblia etíope completa: los 88 libros de su canon, '
                  'leídos de corrido como un audiolibro. Toca un libro para '
                  'escucharlo.',
                  style: theme.textTheme.bodyMedium?.copyWith(
                    color: colors.onSurfaceVariant,
                  ),
                ),
                const SizedBox(height: 6),
                Text(
                  'Texto: Ing. Oseas Nahun Montalvo Rogel '
                  '(La Biblia Etíope en JSON). Créditos completos al final.',
                  style: theme.textTheme.bodySmall?.copyWith(
                    color: colors.onSurfaceVariant,
                  ),
                ),
                const SizedBox(height: 20),
                _Player(library: library),
                const SizedBox(height: 24),
                Text('Libros', style: theme.textTheme.titleLarge),
              ],
            ),
          ),
        ),
        SliverList.builder(
          itemCount: library.books.length,
          itemBuilder: (context, i) => _BookTile(library: library, index: i),
        ),
        SliverPadding(
          padding: const EdgeInsets.fromLTRB(24, 16, 24, 32),
          sliver: SliverToBoxAdapter(
            child: Text(
              library.credit,
              style: theme.textTheme.bodySmall?.copyWith(
                color: colors.onSurfaceVariant,
              ),
            ),
          ),
        ),
      ],
    );
  }
}

/// Lo que suena ahora, con sus botones.
class _Player extends ConsumerWidget {
  const _Player({required this.library});

  final AudioLibrary library;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    final s = ref.watch(audiobookProvider);
    final controller = ref.read(audiobookProvider.notifier);
    final book = library.books[s.book];
    final total = book.chapters.length;
    return Card(
      elevation: 0,
      color: colors.secondaryContainer,
      child: Padding(
        padding: const EdgeInsets.fromLTRB(20, 18, 20, 12),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              s.playing ? 'ESCUCHANDO' : 'CONTINUAR',
              style: theme.textTheme.labelMedium?.copyWith(
                color: colors.onSecondaryContainer,
                letterSpacing: 1.2,
              ),
            ),
            const SizedBox(height: 6),
            Text(book.name, style: theme.textTheme.headlineSmall),
            Text(
              'Capítulo ${s.chapter + 1} de $total',
              style: theme.textTheme.bodyMedium,
            ),
            const SizedBox(height: 12),
            LinearProgressIndicator(
              value: (s.chapter + 1) / total,
              minHeight: 4,
              borderRadius: BorderRadius.circular(2),
            ),
            const SizedBox(height: 8),
            Row(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                TextButton(
                  key: const Key('audiobook-rate'),
                  onPressed: controller.nextRate,
                  child: Text('${s.rate.toString().replaceAll('.0', '')}×'),
                ),
                IconButton(
                  tooltip: 'Capítulo anterior',
                  iconSize: 36,
                  onPressed: controller.previousChapter,
                  icon: const Icon(Icons.skip_previous_rounded),
                ),
                const SizedBox(width: 8),
                IconButton.filled(
                  key: const Key('audiobook-play'),
                  tooltip: s.playing ? 'Pausar' : 'Escuchar',
                  iconSize: 44,
                  onPressed: s.playing ? controller.pause : controller.play,
                  icon: Icon(
                    s.playing ? Icons.pause_rounded : Icons.play_arrow_rounded,
                  ),
                ),
                const SizedBox(width: 8),
                IconButton(
                  tooltip: 'Capítulo siguiente',
                  iconSize: 36,
                  onPressed: controller.nextChapter,
                  icon: const Icon(Icons.skip_next_rounded),
                ),
                const SizedBox(width: 48),
              ],
            ),
          ],
        ),
      ),
    );
  }
}

/// Un libro de la lista: tocarlo empieza a leerlo; el botón de la derecha
/// deja escoger el capítulo.
class _BookTile extends ConsumerWidget {
  const _BookTile({required this.library, required this.index});

  final AudioLibrary library;
  final int index;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final book = library.books[index];
    final s = ref.watch(audiobookProvider);
    final current = s.book == index;
    final controller = ref.read(audiobookProvider.notifier);
    final chapters = book.chapters.length;
    return ListTile(
      contentPadding: const EdgeInsets.symmetric(horizontal: 24),
      selected: current,
      leading: Icon(
        current && s.playing
            ? Icons.graphic_eq_rounded
            : Icons.menu_book_outlined,
      ),
      title: Text(book.name),
      subtitle: Text(chapters == 1 ? '1 capítulo' : '$chapters capítulos'),
      onTap: () =>
          controller.select(index, current ? s.chapter : 0, play: true),
      trailing: chapters == 1
          ? null
          : IconButton(
              tooltip: 'Escoger capítulo',
              icon: const Icon(Icons.format_list_numbered_rounded),
              onPressed: () => showModalBottomSheet<void>(
                context: context,
                showDragHandle: true,
                isScrollControlled: true,
                builder: (context) => SafeArea(
                  child: Padding(
                    padding: const EdgeInsets.fromLTRB(20, 0, 20, 20),
                    child: Column(
                      mainAxisSize: MainAxisSize.min,
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          book.name,
                          style: Theme.of(context).textTheme.titleLarge,
                        ),
                        const SizedBox(height: 12),
                        Flexible(
                          child: SingleChildScrollView(
                            child: Wrap(
                              spacing: 8,
                              runSpacing: 8,
                              children: [
                                for (var c = 0; c < chapters; c++)
                                  ActionChip(
                                    label: Text('${c + 1}'),
                                    onPressed: () {
                                      Navigator.pop(context);
                                      controller.select(index, c, play: true);
                                    },
                                  ),
                              ],
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            ),
    );
  }
}
