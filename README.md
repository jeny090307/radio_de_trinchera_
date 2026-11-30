# Radio de Trinchera (Foxhole Radio)

Proyecto estudiantil de la Universidad Politécnica de Atlautla, Grupo 111.
Alumnas: Del Rosario Valencia Fernanada, Maretzy Saday Castro Valencia, Reyes Daiz Alexa Hiromi.
Profesor: García Lara Javier.

Receptor de radio de cristal improvisado, sin pilas ni baterías, que funciona solo con la energía de la propia onda de radio. Detector: cuchilla de afeitar oxidada con mina de lápiz.

## Contenido

- `index.html` — página web con todo el reporte.
- `css/style.css` y `js/app.js` — diseño, calculadora de resonancia y registro de pruebas.
- `backend/server.py` — servidor en Python (solo biblioteca estándar) con API REST.
- `database/schema.sql` — base de datos SQLite: leyes, materiales y pruebas de recepción.
- `docs/APK.md` — cómo construir el APK con Capacitor y Android Studio.
- `docs/GUIA-GITHUB.md` — cómo subirlo a GitHub.

## Calculadora de resonancia

f = 1 / (2 · π · √(L · C)). Escribe la inductancia (L) y la capacitancia (C) y te dice a qué frecuencia sintoniza y si cae en la banda de AM (530 a 1700 kHz).

## Servidor local

```
python backend/server.py
```
y abre http://localhost:8000. Sin el servidor, la página abre directo con `index.html` y las pruebas se guardan en el navegador.

## GitHub Pages

Ver `docs/GUIA-GITHUB.md`. La versión plana (`radio-trinchera-web-plano.zip`) trae los archivos sueltos en la raíz para subirlos por la web de GitHub.
