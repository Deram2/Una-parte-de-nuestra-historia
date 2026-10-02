# Tira fotográfica

Página estática con una tira central de seis fotos y mensajes a ambos lados. Python genera `index.html` a partir de las fotos y archivos de texto. No requiere instalar paquetes.

## 1. Agrega tus fotos

Coloca exactamente seis imágenes en `fotos/`. Se admiten JPG, JPEG, PNG, WEBP y GIF. Usa nombres ordenables para controlar el orden, por ejemplo:

```
fotos/
  01-primer-recuerdo.jpg
  02-viaje.png
  03-juntos.jpg
  04-aventura.webp
  05-celebracion.jpg
  06-final.jpg
```

## 2. Edita los textos

- `titulo.txt`: título de la página (se usa la primera línea).
- `mensajes/izquierda.txt`: un mensaje por línea para el lado izquierdo.
- `mensajes/derecha.txt`: un mensaje por línea para el lado derecho.

Puedes agregar o quitar mensajes; las líneas vacías se ignoran. Guarda los archivos como UTF-8.

## 3. Genera y revisa la página

En una terminal abierta dentro de esta carpeta ejecuta:

```bash
python generar.py
```

En Windows también puedes usar `py generar.py`. Se creará `index.html`. Abre ese archivo en tu navegador para revisarlo. Cada vez que cambies fotos o textos, vuelve a ejecutar el generador.

## 4. Publícala con GitHub Pages

Sube al repositorio `index.html`, `estilos.css`, `titulo.txt`, `mensajes/`, `fotos/` y `generar.py`. En GitHub abre **Settings → Pages**, elige **Deploy from a branch**, selecciona la rama principal y la carpeta `/ (root)`, y guarda.

GitHub Pages sirve archivos estáticos: Python se ejecuta en tu computadora para crear el HTML. Después GitHub publica el `index.html` generado junto con las fotos y el CSS.
