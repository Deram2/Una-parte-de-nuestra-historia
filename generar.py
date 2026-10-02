#!/usr/bin/env python3
"""Genera index.html para una página estática de tira fotográfica."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHOTOS_DIR = ROOT / "fotos"
SUPPORTED = {".jpg", ".jpeg", ".png", ".webp", ".gif"}


def read_lines(path: Path) -> list[str]:
    if not path.exists():
        raise SystemExit(f"Falta el archivo requerido: {path.relative_to(ROOT)}")
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    title_lines = read_lines(ROOT / "titulo.txt")
    title = title_lines[0]

    photos = sorted(
        (p for p in PHOTOS_DIR.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED),
        key=lambda p: p.name.lower(),
    ) if PHOTOS_DIR.exists() else []
    if len(photos) != 6:
        raise SystemExit(
            f"Se necesitan exactamente 6 imágenes en fotos/; encontré {len(photos)}. "
            "Puedes usar JPG, JPEG, PNG, WEBP o GIF."
        )

    left_messages = read_lines(ROOT / "mensajes" / "izquierda.txt")
    right_messages = read_lines(ROOT / "mensajes" / "derecha.txt")

    photo_html = "\n".join(
        f'          <figure class="photo"><img src="{escape("fotos/" + p.name, quote=True)}" '
        f'alt="Foto {i}" loading="eager"></figure>'
        for i, p in enumerate(photos, start=1)
    )
    left_html = "\n".join(f'          <p class="note">{escape(m)}</p>' for m in left_messages)
    right_html = "\n".join(f'          <p class="note">{escape(m)}</p>' for m in right_messages)

    html = f'''<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f5eee8">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="estilos.css">
</head>
<body>
  <main class="page">
    <header class="heading"><p class="eyebrow">Un recuerdo para guardar</p><h1>{escape(title)}</h1></header>
    <section class="layout" aria-label="Tira de fotos y mensajes">
      <aside class="messages messages-left" aria-label="Mensajes a la izquierda">{left_html}
      </aside>
      <div class="photo-strip" aria-label="Tira con seis fotografías">
{photo_html}
        <p class="strip-caption">Un instante, para siempre</p>
      </div>
      <aside class="messages messages-right" aria-label="Mensajes a la derecha">{right_html}
      </aside>
    </section>
    <footer>Hecho con cariño</footer>
  </main>
</body>
</html>
'''
    (ROOT / "index.html").write_text(html, encoding="utf-8")
    print("Listo: se generó index.html con 6 fotos y los mensajes.")


if __name__ == "__main__":
    main()
