# سوبر ماركت ريتا - بناء APK Android

هذه النسخة مرتبة للرفع إلى GitHub ثم البناء على Codemagic، أو البناء محليًا على ويندوز.

## محتويات مهمة

- `lib/` كود التطبيق.
- `assets/images/` صور التطبيق والشعار.
- `pubspec.yaml` إعدادات Flutter والمكتبات.
- `codemagic.yaml` إعداد بناء APK على Codemagic.
- `tool/apply_android_internet_fix.py` يضيف صلاحيات الإنترنت وإعدادات الشبكة بعد إنشاء مجلد Android.
- `tool/build_apk_windows.bat` يبني APK محليًا على ويندوز.
- `tool/prepare_android.bat` يجهّز المشروع للتشغيل المحلي.

## الرفع إلى GitHub

1. أنشئ مستودع جديد باسم مثل:
   `RitaSupermarketFinal`
2. لا تضف README ولا `.gitignore` ولا License من GitHub.
3. افتح هذا المجلد بعد فك الضغط.
4. حدد كل المحتويات داخل المجلد واسحبها إلى صفحة Upload في GitHub.
5. اضغط Commit changes.

## البناء على Codemagic

1. اربط Codemagic مع GitHub.
2. اختر مستودع `RitaSupermarketFinal`.
3. اختر YAML configuration.
4. شغّل Workflow باسم `Build Android APK` أو `android-apk`.
5. بعد النجاح حمّل الملف:
   `build/app/outputs/flutter-apk/app-release.apk`

> ملاحظة: لا تحتاج إضافة صلاحية الإنترنت يدويًا. ملف `codemagic.yaml` يشغّل سكربت الإصلاح تلقائيًا.

## البناء محليًا على ويندوز

من داخل مجلد المشروع شغّل:

```bat
tool\build_apk_windows.bat
```

أو يدويًا:

```bash
flutter create --platforms=android .
python tool/apply_android_internet_fix.py
flutter pub get
flutter build apk --release
```

الملف الناتج غالبًا:

```text
build/app/outputs/flutter-apk/app-release.apk
```

## فحص الإنترنت وتلجرام

بعد تثبيت APK:

1. افتح شاشة `إعدادات تلجرام`.
2. اضغط `فحص اتصال تلجرام`.
3. إذا ظهر نجاح، جرّب `تجربة الإرسال`.
4. إذا فشل، جرّب شبكة أخرى أو VPN وتأكد أن التوكن والـ Chat ID صحيحان.
