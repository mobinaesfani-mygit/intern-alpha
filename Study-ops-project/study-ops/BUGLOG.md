# BUGLOG

## 1. Crash روی \r تنها
- علامت: import_deck خطای csv.Error می‌داد.
- علت: StringIO بدون newline='' به csv.reader داده می‌شد.
- درمان: io.StringIO(text, newline='')
- تست نگهبان: test_lone_carriage_return_does_not_crash

## 2. پذیرفتن nan و inf
- علامت: کارت عددی با جواب nan ساخته می‌شد و هیچ جوابی درست نبود.
- علت: float مقدار nan و inf را قبول می‌کند.
- درمان: بررسی با math.isfinite در make_card
- تست نگهبان: test_number_must_be_finite

## 3. BOM و رمزگذاری فایل
- علامت: فایل Excel با نویسه‌ی نامرئی BOM شروع می‌شد و فایل غیر UTF-8 خطای خام می‌داد.
- علت: فایل بدون مدیریت BOM و خطای رمزگذاری خوانده می‌شد.
- درمان: read_deck_file با utf-8-sig و DeckFileError
- تست نگهبان: tests/test_files.py

## 4. Crash در مرور کارت عددی
- علامت: برای جواب 6e23 برنامه TypeError می‌داد.
- علت: to_number جواب کارت را None برمی‌گرداند.
- درمان: اگر None بود، grade جواب کارت را با float می‌خواند.
- تست نگهبان: test_number_card_that_to_number_cannot_read