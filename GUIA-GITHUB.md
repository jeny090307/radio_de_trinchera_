# Cómo subir la Radio de Trinchera a GitHub

## Opción A: subida web (la más sencilla)

1. Descomprime `radio-trinchera-web-plano.zip` (la versión plana, con los archivos sueltos).
2. En github.com, haz clic en **+** → **New repository**, ponle de nombre `radio-de-trinchera`, Public, SIN README, SIN .gitignore y SIN licencia, y haz clic en **Create repository**.
3. En la página del repositorio vacío haz clic en **uploading an existing file** (o en **Add file → Upload files**).
4. Arrastra EL CONTENIDO de la carpeta plana (los archivos sueltos, no la carpeta), y haz clic en **Commit changes**.
5. Para publicar la página: **Settings → Pages → Source: Deploy from a branch**, Branch **main**, carpeta **/ (root)**, **Save**. Espera 2 o 3 minutos y abre `https://TU_USUARIO.github.io/radio-de-trinchera/`.
Aviso: si subes un archivo con el mismo nombre que uno que ya está, GitHub lo reemplaza sin preguntar.

## Opción B: con git

```
git init
git add .
git commit -m "Radio de Trinchera"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/radio-de-trinchera.git
git push -u origin main
```
GitHub ya no acepta la contraseña de la cuenta para subir por git: se usa un Personal Access Token.
