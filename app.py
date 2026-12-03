"""
Aprende y Participa: derechos de las personas de género no conforme (Puerto Rico)

Ejecutar:  streamlit run app.py
Videos:    guárdalos en la carpeta "videos" como 1.mp4, 2.mp4 ... 7.mp4
"""

import html
import json
from datetime import datetime
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------------------
# EDITA AQUÍ: títulos de tus videos (en orden)
# ---------------------------------------------------------------------------
TITULOS = [
    "Título del video 1",
    "Título del video 2",
    "Título del video 3",
    "Título del video 4",
    "Título del video 5",
    "Título del video 6",
    "Título del video 7",
]

BASE = Path(__file__).parent
VIDEOS_DIR = BASE / "videos"
FORUM_FILE = BASE / "forum.json"
EXTENSIONES = (".mp4", ".webm", ".m4v", ".mov")

# ---------------------------------------------------------------------------
# Contenido de derechos (revisado el 3 de diciembre de 2026)
# ---------------------------------------------------------------------------
REVISADO = "3 de diciembre de 2026"

DERECHOS = [
    (
        "Empleo",
        "La Ley 22 de 2013 prohíbe el discrimen por identidad de género en el empleo, "
        "público o privado.",
        "Ley 22-2013",
        "https://bvirtualogp.pr.gov/ogp/Bvirtual/leyesreferencia/PDF/Derechos%20Civiles/22-2013/22-2013.pdf",
    ),
    (
        "Certificado de nacimiento (hombre o mujer)",
        "Las personas trans nacidas en Puerto Rico que se identifican como hombre o mujer "
        "pueden enmendar el marcador de género de su certificado.",
        "Lambda Legal",
        "https://lambdalegal.org/newsroom/de-la-fuentes-diaz_pr_20260903_ll-disappointed-by-the-first-circuit-decision-on-birth-certificate-case/",
    ),
]

LIMITES = [
    (
        'Marcador "X" para personas no binarias',
        "El 1 de septiembre de 2026, el Primer Circuito revocó el fallo que lo permitía. "
        "El caso regresó al Tribunal de Distrito.",
        "Opinión del Primer Circuito",
        "https://law.justia.com/cases/federal/appellate-courts/ca1/25-1638/25-1638-2026-09-01.html",
    ),
    (
        "Baños en instalaciones gubernamentales",
        "La Ley 26-2026 prohíbe los baños mixtos o neutros de uso múltiple en instalaciones "
        "del gobierno, incluida la Universidad de Puerto Rico.",
        "ACLU de Puerto Rico",
        "https://www.aclu-pr.org/press-releases/during-pride-month-aclu-of-puerto-rico-renews-alert-over-legislative-threats-to-lgbtq-rights/",
    ),
    (
        "Atención de afirmación de género",
        "La Ley 63-2025 la prohíbe para menores de 21 años.",
        "Lawyers for Good Government",
        "https://transrights.lawyersforgoodgovernment.org/transgender-rights-law/puerto+rico/r/recklmoo7RJ1uf0eZ",
    ),
]

# ---------------------------------------------------------------------------
# Estilos
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Aprende y Participa", page_icon="📚",
                   layout="wide", initial_sidebar_state="expanded")

CSS = """
<style>
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background:#F0E7C7 !important; }
.stApp { color:#3B2A20; }
[data-testid="stHeader"] { display:none !important; }
#MainMenu, footer { visibility:hidden; }

#app-header { position:fixed; top:0; left:0; right:0; height:60px; z-index:1000000;
  display:flex; align-items:center; justify-content:space-between; padding:0 16px;
  background:#3B2A20; color:#FFF8E7; transition:transform .3s ease; }
#app-header.header-hidden { transform:translateY(-100%); }
#app-header .brand { font-weight:800; }
#app-header .section { font-weight:400; opacity:.85; }
#hamburger { width:44px; height:44px; flex-shrink:0; background:transparent; border:0;
  color:#FFF8E7; font-size:1.7rem; cursor:pointer; }

[data-testid="stSidebar"] { position:fixed !important; top:0 !important; right:0 !important;
  left:auto !important; height:100dvh !important; width:280px !important;
  min-width:280px !important; max-width:280px !important; z-index:999999 !important;
  background:#8F4E37 !important; padding-top:70px;
  transform:translateX(105%) !important; visibility:hidden; transition:transform .3s ease; }
body.menu-open [data-testid="stSidebar"] { transform:translateX(0) !important; visibility:visible; }
[data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarResizeHandle"] { display:none !important; }
[data-testid="stSidebar"] * { color:#FFF8E7 !important; }
[data-testid="stSidebar"] div[role="radiogroup"] label { width:100%; padding:10px 14px;
  border-radius:10px; background:#ffffff1a; margin-bottom:6px; }
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) { background:#E0D06E; }
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) * { color:#3B2A20 !important; }

[data-testid="stMainBlockContainer"] { padding-top:84px !important; max-width:1100px; }
.page-title { font-size:2rem; font-weight:800; color:#3B2A20; }
.page-sub { color:#3B2A20; margin-bottom:12px; }

/* Masonry: 2 columnas en computadora, 1 en celular, siempre en orden */
.st-key-masonry { display:block !important; column-count:2; column-gap:16px; }
.st-key-masonry > * { display:inline-block; width:100% !important; break-inside:avoid; margin-bottom:16px; }
[class*="st-key-card-"] { background:#8F4E37; border-radius:16px; padding:14px; }
.card-title { color:#FFF8E7; font-weight:700; font-size:1.05rem; }
.placeholder { display:flex; align-items:center; justify-content:center; text-align:center;
  padding:12px; border:2px dashed #FFF8E7; border-radius:12px; color:#FFF8E7; }
@media (max-width:640px) { .st-key-masonry { column-count:1; } }

.info, .post { background:#8F4E37; color:#FFF8E7; border-radius:14px; padding:16px 20px;
  overflow-wrap:anywhere; }
.info h4 { margin:0 0 6px; padding:0; color:#FFF8E7; }
.info a { color:#FFF8E7; text-decoration:underline; }
.post p { margin:4px 0 0; white-space:pre-wrap; }
[data-testid="stWidgetLabel"] * { color:#3B2A20 !important; }
.stFormSubmitButton button { background:#8F4E37; color:#FFF8E7; border:0; font-weight:700; }
</style>
"""

# El script se inserta una sola vez en la página principal para que no dependa del iframe.
JS = """
<script>
const doc = window.parent.document;
if (!doc.getElementById("app-behavior")) {
  const s = doc.createElement("script");
  s.id = "app-behavior";
  s.textContent = `
    document.addEventListener("click", e => {
      if (e.target.closest("#hamburger")) document.body.classList.toggle("menu-open");
      else if (!e.target.closest('[data-testid="stSidebar"]') || e.target.closest("label"))
        document.body.classList.remove("menu-open");
    });
    document.addEventListener("keydown", e => {
      if (e.key === "Escape") document.body.classList.remove("menu-open");
    });
    let lastY = 0;
    document.addEventListener("scroll", e => {
      const el = e.target === document ? document.documentElement : e.target;
      if (!el.matches('html, [data-testid="stMain"], [data-testid="stAppViewContainer"]')) return;
      const y = el.scrollTop, h = document.getElementById("app-header");
      if (!h || Math.abs(y - lastY) < 8) return;
      h.classList.toggle("header-hidden", y > lastY && y > 60);
      lastY = y;
    }, true);
  `;
  doc.body.appendChild(s);
}
</script>
"""


def titulo_pagina(titulo: str, subtitulo: str) -> None:
    st.markdown(f'<div class="page-title">{titulo}</div><div class="page-sub">{subtitulo}</div>',
                unsafe_allow_html=True)


def buscar_video(numero: int):
    if not VIDEOS_DIR.exists():
        return None
    for archivo in sorted(VIDEOS_DIR.iterdir()):
        if archivo.stem == str(numero) and archivo.suffix.lower() in EXTENSIONES:
            return archivo
    return None


def view_videos() -> None:
    titulo_pagina("🎬 Videos", "Mira y aprende.")
    with st.container(key="masonry"):
        for i, titulo in enumerate(TITULOS):
            numero = i + 1
            with st.container(key=f"card-{numero}"):
                video = buscar_video(numero)
                if video:
                    st.video(str(video))
                else:
                    alto = [180, 240, 200, 260][i % 4]
                    st.markdown(f'<div class="placeholder" style="height:{alto}px">'
                                f'🎬 Video {numero} próximamente</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="card-title">{html.escape(titulo)}</div>',
                            unsafe_allow_html=True)


def tarjetas(lista) -> None:
    for titulo, texto, fuente, url in lista:
        st.markdown(
            f'<div class="info"><h4>{titulo}</h4><div>{texto}</div>'
            f'<a href="{url}" target="_blank">Fuente: {fuente}</a></div>',
            unsafe_allow_html=True)


def view_derechos() -> None:
    titulo_pagina("⚖️ Derechos", "Personas de género no conforme en Puerto Rico.")
    st.subheader("Derechos y protecciones")
    tarjetas(DERECHOS)
    st.subheader("Límites actuales")
    tarjetas(LIMITES)
    st.caption(f"Revisado el {REVISADO}. Las leyes y los casos pueden cambiar. "
               "Esto es material educativo, no asesoría legal.")


def leer_posts() -> list:
    try:
        return json.loads(FORUM_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def view_forum() -> None:
    titulo_pagina("💬 Forum", "Participa con respeto. Puedes usar un seudónimo y no compartas datos personales.")
    with st.form("nuevo_post", clear_on_submit=False):
        autor = st.text_input("Nombre o seudónimo (opcional)", max_chars=40)
        mensaje = st.text_area("Mensaje", max_chars=500)
        enviar = st.form_submit_button("Publicar")

    if enviar:
        if mensaje.strip():
            posts = leer_posts()
            posts.insert(0, {"autor": autor.strip() or "Anónimo", "mensaje": mensaje.strip(),
                             "fecha": datetime.now().strftime("%d/%m/%Y")})
            FORUM_FILE.write_text(json.dumps(posts, ensure_ascii=False, indent=2), encoding="utf-8")
            st.success("Mensaje publicado.")
        else:
            st.warning("Escribe un mensaje antes de publicar.")

    posts = leer_posts()
    if not posts:
        st.write("Todavía no hay mensajes. Sé la primera persona en participar.")
    for p in posts:
        st.markdown(f'<div class="post"><b>{html.escape(p["autor"])}</b> · {p["fecha"]}'
                    f'<p>{html.escape(p["mensaje"]).replace(chr(10), "<br>")}</p></div>',
                    unsafe_allow_html=True)


VISTAS = {"Derechos": view_derechos, "Videos": view_videos, "Forum": view_forum}

st.markdown(CSS, unsafe_allow_html=True)
with st.sidebar:
    st.markdown("## Menú")
    pagina = st.radio("Navegación", list(VISTAS), index=1, key="pagina",
                      label_visibility="collapsed")

st.markdown(
    f'<div id="app-header"><span class="brand">📚 Aprende y Participa '
    f'<span class="section">· {pagina}</span></span>'
    f'<button id="hamburger" type="button" aria-label="Abrir o cerrar menú">☰</button></div>',
    unsafe_allow_html=True)

VISTAS[pagina]()
components.html(JS, height=0)
