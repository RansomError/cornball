import 'package:flutter_test/flutter_test.dart';
import 'package:handy_compress/main.dart';

void main() {
  testWidgets('Handy Compress home screen renders', (tester) async {
    await tester.pumpWidget(const HandyCompressApp());

    expect(find.text('Handy Compress'), findsOneWidget);
    expect(find.text('Видео не выбрано'), findsOneWidget);
    expect(find.text('Выбрать видео'), findsOneWidget);
    expect(find.byType(TextField), findsOneWidget);
  });
}
