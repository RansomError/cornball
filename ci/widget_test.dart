import 'package:flutter_test/flutter_test.dart';
import 'package:handy_compress/main.dart';

void main() {
  testWidgets('Handy Compress opens without selecting a file', (tester) async {
    await tester.pumpWidget(const HandyCompressApp());
    expect(find.text('Handy Compress'), findsOneWidget);
    expect(find.text('Видео не выбрано'), findsOneWidget);

    final compressButton = find.text('Сжать видео');
    await tester.scrollUntilVisible(
      compressButton,
      300,
      scrollable: find.byType(Scrollable).first,
    );
    await tester.pumpAndSettle();
    expect(compressButton, findsOneWidget);
  });
}
