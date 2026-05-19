# إصلاح اتصال تلجرام والإنترنت

تم تعديل هذه النسخة لتكون أوضح وأسهل في البناء على الهاتف والكمبيوتر.

## التعديلات التي تمت

1. إضافة سكربت ثابت:
   `tool/apply_android_internet_fix.py`

2. السكربت يضيف تلقائيًا إلى AndroidManifest:
   - `android.permission.INTERNET`
   - `android.permission.ACCESS_NETWORK_STATE`

3. السكربت يضيف إعدادات الشبكة داخل التطبيق:
   - `android:usesCleartextTraffic="true"`
   - `android:networkSecurityConfig="@xml/network_security_config"`

   هذا يفيد إذا أردت لاحقًا ربط التطبيق مع سيرفر محلي أو Python عبر HTTP، وليس تلجرام فقط.

4. تحديث `codemagic.yaml` ليشغّل إصلاح الإنترنت مباشرة بعد:

```bash
flutter create --platforms=android .
```

5. تحديث ملفات ويندوز:
   - `tool/prepare_android.bat`
   - `tool/build_apk_windows.bat`

6. تحسين فحص تيليجرام داخل التطبيق:
   - فحص DNS
   - فحص HTTPS
   - إظهار رسالة أوضح بدل رسالة عامة.

## طريقة البناء على Codemagic

ارفع المشروع إلى GitHub كما هو، ثم شغّل Workflow:

`Build Android APK`

سيتم تنفيذ الخطوات تلقائيًا:

```bash
flutter create --platforms=android .
python3 tool/apply_android_internet_fix.py
flutter pub get
flutter build apk --release
```

## طريقة البناء على ويندوز

من داخل مجلد المشروع شغّل:

```bat
tool\build_apk_windows.bat
```

أو للتجهيز فقط:

```bat
tool\prepare_android.bat
```

## الاختبار بعد تثبيت APK

1. افتح التطبيق.
2. ادخل إلى: القائمة الجانبية → إعدادات تلجرام.
3. أدخل Bot Token و Chat ID.
4. فعّل البوت.
5. اضغط: `فحص اتصال تلجرام`.
6. بعدها اضغط: `تجربة الإرسال`.

## تنبيه أمان

لا تضع التوكن داخل الكود ولا ترسله في صور عامة. إذا ظهر التوكن في صورة أو محادثة، يفضّل تجديده من BotFather باستخدام `/revoke`.
