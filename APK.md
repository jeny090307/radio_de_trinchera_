# APK de la Radio de Trinchera

El archivo .apk NO viene incluido: se construye en tu computadora con Android Studio y Capacitor.

1. Instala Node.js y Android Studio.
2. En la carpeta del proyecto: `npm install`
3. `npm run android:add` (solo la primera vez)
4. `npm run android:sync`
5. `npm run android:open` y en Android Studio: Build → Build APK(s).
6. El APK queda en `android/app/build/outputs/apk/debug/app-debug.apk`.
