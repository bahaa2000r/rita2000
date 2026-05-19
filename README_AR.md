# سوبر ماركت ريتا - Flutter Android

هذه نسخة Flutter Android محسّنة تحتوي على:

- صفحة تسجيل دخول.
- الحسابات:
  - `abd / 123`
  - `m / 123`
  - `d / 123`
  - `s / 123`
- واجهة عربية RTL.
- ألوان داكنة مشابهة للبرنامج الحالي.
- شريط جانبي يمين.
- شعار المتجر.
- أزرار كبيرة.
- جداول بيانات.
- شاشات قابلة للتمرير.
- شاشة إعدادات تلجرام.
- خدمة إرسال تلجرام عبر Bot Token و Chat ID.
- دعم بوتين:
  - Bot 1: بوت الإشعارات.
  - Bot 2: بوت الأوامر والتقارير.
- زر فحص اتصال تلجرام.
- إضافة صلاحية الإنترنت تلقائيًا أثناء بناء Android.

## تشغيل المشروع

بعد فك الضغط، افتح CMD أو PowerShell داخل المجلد ونفذ:

```powershell
flutter create --platforms=android .
python tool/apply_android_internet_fix.py
flutter pub get
flutter run
```

أو استخدم ملف التجهيز:

```bat
tool\prepare_android.bat
```

## بناء APK

```bat
tool\build_apk_windows.bat
```

أو يدويًا:

```powershell
flutter create --platforms=android .
python tool/apply_android_internet_fix.py
flutter pub get
flutter build apk --release
```

الملف الناتج غالبًا:

```text
build/app/outputs/flutter-apk/app-release.apk
```

## إعداد تلجرام

من داخل التطبيق:

1. افتح شاشة إعدادات تلجرام.
2. أدخل Bot Token.
3. أدخل Chat ID.
4. فعّل البوت المطلوب.
5. اضغط `فحص اتصال تلجرام`.
6. اضغط `تجربة الإرسال`.

بعد نجاح التجربة، التطبيق يصبح مربوطًا بتلجرام.

## ملاحظات مهمة

- لا يتم حفظ التوكن داخل الكود، بل داخل إعدادات التطبيق على الجهاز.
- إذا فشل الاتصال بتيليجرام، جرّب شبكة أخرى أو VPN.
- إذا أردت ربط التطبيق لاحقًا مع Python أو سيرفر محلي عبر HTTP، فقد تم تفعيل إعدادات الشبكة المناسبة داخل Android.
