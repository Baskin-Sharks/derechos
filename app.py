"""
Conoce tus Derechos — Museo educativo digital
Aplicación educativa en Streamlit.

Ejecutar:
    pip install -r requirements.txt
    streamlit run app.py

Privacidad:
- No hay cuentas, formularios, comentarios enviados ni almacenamiento de visitantes.
- El foro contiene únicamente diálogos de muestra con personajes ficticios.
- Los videos se incrustan mediante YouTube Privacy Enhanced Mode. YouTube puede
  procesar datos técnicos cuando se reproduce contenido; esto no garantiza
  ausencia total de procesamiento por terceros.
"""

import html
import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------------
# CONFIGURACIÓN DEL CONTENIDO
# ---------------------------------------------------------------------

REPO_RAW = (
    "https://raw.githubusercontent.com/Baskin-Sharks/derechos/"
    "576449462471bf3cc93d5d02020b2b71c439ece8/Imagenes/"
)

# Los videos se mantienen en el orden proporcionado por el equipo.
VIDEOS = [
    {
        "numero": 1,
        "youtube_id": "rMizWVmnEZA",
        "titulo": "Derecho a tener derechos",
        "pdf": "Acceso-Justicia-FINAL.pdf",
        "tema_pdf": "Acceso a la justicia",
    },
    {
        "numero": 2,
        "youtube_id": "fMN7G4piQV0",
        "titulo": "Derecho a la educación",
        "pdf": "Derecho-FINAL.pdf",
        "tema_pdf": "Derechos",
    },
    {
        "numero": 3,
        "youtube_id": "1ZD-S44Y36E",
        "titulo": "Derecho al acceso a la información",
        "pdf": "Dignidad-FINAL.pdf",
        "tema_pdf": "Dignidad",
    },
    {
        "numero": 4,
        "youtube_id": "KL3BpPgW2FY",
        "titulo": "Derecho a la participación política",
        "pdf": "Educacion-FINAL.pdf",
        "tema_pdf": "Educación",
    },
    {
        "numero": 5,
        "youtube_id": "YurWptHGE5M",
        "titulo": "Derecho al acceso a la justicia",
        "pdf": "Informacion-FINAL.pdf",
        "tema_pdf": "Información",
    },
    {
        "numero": 6,
        "youtube_id": "p4gJn6G36VM",
        "titulo": "Derecho al trabajo",
        "pdf": "Opinion-Politica-FINAL.pdf",
        "tema_pdf": "Opinión política",
    },
    {
        "numero": 7,
        "youtube_id": "yTGCsf9OpmA",
        "titulo": "Derecho a la dignidad",
        "pdf": "Trabajo-FINAL.pdf",
        "tema_pdf": "Trabajo",
    },
]

# IMPORTANTE:
# La relación PDF-video anterior es provisional y se basa en el orden y los
# nombres de archivo, no en una verificación del contenido audiovisual.
# Cambia el valor "pdf" del video correspondiente cuando confirmes el pareo.

# Personajes inventados para demostrar cómo podría verse una conversación.
# No son usuarios, testimonios, citas ni experiencias reales.
PERSONAJES = [
    {
        "nombre": "Alex Rivera",
        "pronombres": "elle",
        "color": "#F1D9A7",
        "texto": (
            "Cuando una institución no conoce bien nuestros derechos, "
            "¿qué recursos educativos podemos compartir para que más personas "
            "sepan dónde buscar orientación?"
        ),
    },
    {
        "nombre": "Mar Solís",
        "pronombres": "ella",
        "color": "#D7E3D0",
        "texto": (
            "A mí me parece importante explicar los derechos con palabras "
            "claras. La información debe ser accesible, respetuosa y fácil "
            "de encontrar."
        ),
    },
    {
        "nombre": "Noa Vélez",
        "pronombres": "elle",
        "color": "#E8D5E8",
        "texto": (
            "También debemos distinguir entre información educativa y "
            "asesoría legal. Si una situación es urgente, conviene acudir "
            "a una organización o profesional cualificado."
        ),
    },
    {
        "nombre": "Cris Santiago",
        "pronombres": "él",
        "color": "#D6E5EC",
        "texto": (
            "¿Cómo podemos apoyar a alguien sin asumir qué necesita? "
            "Escuchar, respetar su identidad y preguntarle qué apoyo desea "
            "puede ser un buen comienzo."
        ),
    },
]

st.set_page_config(
    page_title="Conoce tus Derechos | Museo educativo",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------
# ESTILOS
# ---------------------------------------------------------------------

st.markdown(
    """
    <style>
    :root {
        --crema: #F5EEDC;
        --papel: #FFF9ED;
        --cafe: #38271F;
        --terracota: #87452F;
        --terracota-oscuro: #65301F;
        --oliva: #596044;
        --borde: #C9B99B;
        --amarillo: #F1D9A7;
        --amarillo-oscuro: #E6C98C;
        --amarillo-borde: #8B6B35;
    }
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: var(--crema);
        color: var(--cafe);
    }
    [data-testid="stHeader"] { background: transparent; }

    /* ---------- Menú lateral: panel desplegable a la derecha ---------- */
    /* Variables de tamaño: computadora por defecto, celular más abajo. */
    :root {
        --menu-ancho: 320px;
        --boton-menu: 48px;
        --menu-margen: 12px;
    }

    /* Estado ABIERTO (computadora y celular): panel fijo a la derecha. */
    [data-testid="stSidebar"] {
        position: fixed !important;
        top: 0 !important;
        right: 0 !important;
        left: auto !important;
        bottom: auto !important;
        margin: 0 !important;
        height: 100vh !important;
        height: 100dvh !important;
        width: min(var(--menu-ancho), 88vw) !important;
        min-width: min(var(--menu-ancho), 88vw) !important;
        max-width: min(var(--menu-ancho), 88vw) !important;
        z-index: 999999 !important;
        overflow-y: auto !important;
        overflow-x: hidden !important;
        background: #65301F !important;
        border-left: 4px solid #D6B77A !important;
        border-right: 0 !important;
        padding: 0 !important;
        box-shadow: -8px 0 24px rgba(56,39,31,.25);
        transition: transform .25s ease, visibility .25s ease;
    }
    [data-testid="stSidebar"][aria-expanded="true"] {
        display: block !important;
        transform: translateX(0) !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
    }
    /* Estado CERRADO: sale completamente por la derecha, sin asomarse. */
    [data-testid="stSidebar"][aria-expanded="false"],
    [data-testid="stSidebar"]:not([aria-expanded="true"]) {
        display: none !important;
        visibility: hidden !important;
        transform: translateX(110%) !important;
        right: -120% !important;
        width: 0 !important;
        min-width: 0 !important;
        max-width: 0 !important;
        border: 0 !important;
        box-shadow: none !important;
        pointer-events: none !important;
        opacity: 0 !important;
    }
    [data-testid="stSidebar"][aria-expanded="false"] *,
    [data-testid="stSidebar"]:not([aria-expanded="true"]) * {
        visibility: hidden !important;
    }
    [data-testid="stSidebarContent"] {
        height: 100% !important;
        padding: 0 16px 24px 16px !important;
    }
    [data-testid="stSidebarUserContent"] {
        padding-top: .5rem !important;
    }
    /* El ancho es fijo: se oculta el tirador de redimensionar. */
    [data-testid="stSidebarResizeHandle"],
    [data-testid="stSidebarResizer"] {
        display: none !important;
    }

    /* Botón de cerrar (✕) dentro del panel abierto, arriba a la derecha. */
    [data-testid="stSidebarHeader"] {
        display: flex !important;
        justify-content: flex-end !important;
        align-items: center !important;
        padding: calc(var(--menu-margen) + env(safe-area-inset-top, 0px)) 0 4px 0 !important;
        min-height: calc(var(--boton-menu) + var(--menu-margen)) !important;
    }
    [data-testid="stSidebarHeader"] > a,
    [data-testid="stSidebarHeader"] [data-testid="stLogoLink"] {
        display: none !important;
    }
    [data-testid="stSidebarCollapseButton"] {
        margin-left: auto !important;
    }
    [data-testid="stSidebarCollapseButton"] button {
        position: relative !important;
        width: var(--boton-menu) !important;
        height: var(--boton-menu) !important;
        min-height: var(--boton-menu) !important;
        border: 2px solid #D6B77A !important;
        border-radius: 10px !important;
        background: #87452F !important;
        overflow: hidden;
    }
    [data-testid="stSidebarCollapseButton"] button * {
        font-size: 0 !important;
        color: transparent !important;
        fill: transparent !important;
    }
    [data-testid="stSidebarCollapseButton"] button svg {
        display: none !important;
    }
    [data-testid="stSidebarCollapseButton"] button::after {
        content: "✕";
        position: absolute;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #FFF9ED;
        font-size: 1.3rem;
        line-height: 1;
        pointer-events: none;
    }

    /* Botón hamburguesa (☰): visible solo con el menú CERRADO. */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="collapsedControl"],
    [data-testid="stExpandSidebarButton"] {
        position: fixed !important;
        top: calc(var(--menu-margen) + env(safe-area-inset-top, 0px)) !important;
        right: calc(var(--menu-margen) + env(safe-area-inset-right, 0px)) !important;
        left: auto !important;
        bottom: auto !important;
        z-index: 1000000 !important;
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        transform: none !important;
        margin: 0 !important;
        padding: 0 !important;
        background: #65301F !important;
        border: 2px solid #D6B77A !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 8px rgba(0,0,0,.25);
        width: var(--boton-menu) !important;
        height: var(--boton-menu) !important;
        min-height: var(--boton-menu) !important;
        align-items: center;
        justify-content: center;
        overflow: hidden;
    }
    [data-testid="stSidebarCollapsedControl"] *,
    [data-testid="collapsedControl"] *,
    [data-testid="stExpandSidebarButton"] * {
        color: transparent !important;
        fill: transparent !important;
        font-size: 0 !important;
    }
    [data-testid="stSidebarCollapsedControl"] svg,
    [data-testid="collapsedControl"] svg,
    [data-testid="stExpandSidebarButton"] svg {
        display: none !important;
    }
    [data-testid="stSidebarCollapsedControl"]::after,
    [data-testid="collapsedControl"]::after,
    [data-testid="stExpandSidebarButton"]::after {
        content: "☰";
        position: absolute;
        inset: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #FFF9ED;
        font-size: 1.6rem;
        line-height: 1;
        pointer-events: none;
    }
    /* Con el menú abierto, la hamburguesa se oculta (queda la ✕ del panel). */
    .stApp:has([data-testid="stSidebar"][aria-expanded="true"]) [data-testid="stSidebarCollapsedControl"],
    .stApp:has([data-testid="stSidebar"][aria-expanded="true"]) [data-testid="collapsedControl"],
    .stApp:has([data-testid="stSidebar"][aria-expanded="true"]) [data-testid="stExpandSidebarButton"] {
        display: none !important;
    }
    /* La barra de herramientas de Streamlit se corre para no quedar bajo el botón. */
    [data-testid="stToolbar"] {
        margin-right: calc(var(--boton-menu) + var(--menu-margen)) !important;
    }

    /* Celular: panel casi a todo el ancho, botones táctiles de 44 px. */
    @media (max-width: 800px) {
        :root {
            --menu-ancho: 300px;
            --boton-menu: 44px;
            --menu-margen: 10px;
        }
        [data-testid="stSidebar"] {
            width: min(var(--menu-ancho), 86vw) !important;
            min-width: min(var(--menu-ancho), 86vw) !important;
            max-width: min(var(--menu-ancho), 86vw) !important;
        }
    }
    /* Pantallas muy pequeñas. */
    @media (max-width: 380px) {
        [data-testid="stSidebar"] {
            width: 90vw !important;
            min-width: 90vw !important;
            max-width: 90vw !important;
        }
    }

    [data-testid="stSidebar"] * { color: #FFF9ED !important; }
    [data-testid="stSidebar"] h2 { font-size: 1.35rem; }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
        color: #F5EEDC !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label {
        display: block;
        padding: 11px 12px;
        margin: 7px 0;
        border: 1px solid #D6B77A;
        border-radius: 11px;
        background: #87452F;
        min-height: 44px;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
        background: #F1D9A7 !important;
        border: 2px solid #FFF9ED !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) * {
        color: #38271F !important;
        font-weight: 800 !important;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }
    h1, h2, h3, h4, p, li, label {
        color: var(--cafe);
    }
    h1 { letter-spacing: -0.03em; }
    .eyebrow {
        color: var(--terracota-oscuro);
        font-size: .88rem;
        font-weight: 800;
        letter-spacing: .12em;
        text-transform: uppercase;
    }
    .hero {
        background: var(--cafe);
        color: #FFF8E9;
        border-radius: 22px;
        padding: clamp(24px, 5vw, 52px);
        margin: 0 0 24px 0;
    }
    .hero h1, .hero p, .hero span { color: #FFF8E9 !important; }
    .hero h1 { font-size: clamp(2rem, 5vw, 3.5rem); line-height: 1.08; }
    .hero p { font-size: 1.12rem; max-width: 760px; }
    .museum-card {
        background: var(--papel);
        border: 1px solid var(--borde);
        border-radius: 18px;
        padding: 20px;
        min-height: 150px;
        margin-bottom: 12px;
    }
    .museum-card h3 { margin-top: 0; }

    /* ---------- Cartas del Mapa del museo (amarillas) ---------- */
    [class*="st-key-mapa_"] button {
        width: 100%;
        min-height: 150px;
        height: 100%;
        display: flex;
        align-items: flex-start;
        justify-content: flex-start;
        padding: 18px 20px;
        border-radius: 18px;
        border: 2px solid var(--amarillo-borde);
        background: var(--amarillo) !important;
        color: var(--cafe);
        box-shadow: 0 3px 0 rgba(56,39,31,.12);
    }
    [class*="st-key-mapa_"] button div,
    [class*="st-key-mapa_"] button p {
        text-align: left !important;
        white-space: pre-wrap;
        color: var(--cafe) !important;
        font-size: 1rem;
        font-weight: 650;
    }
    [class*="st-key-mapa_"] button:hover {
        border-color: var(--terracota);
        background: var(--amarillo-oscuro) !important;
    }
    [class*="st-key-mapa_"] button:hover p {
        color: var(--terracota-oscuro) !important;
    }

    /* ---------- Cartas amarillas (Biblioteca e Información) ---------- */
    [class*="st-key-carta_"] {
        background: var(--amarillo);
        border: 2px solid var(--amarillo-borde);
        border-radius: 18px;
        padding: 18px 20px;
        margin: 12px 0;
        box-shadow: 0 3px 0 rgba(56,39,31,.12);
    }
    [class*="st-key-carta_"] h1,
    [class*="st-key-carta_"] h2,
    [class*="st-key-carta_"] h3,
    [class*="st-key-carta_"] p,
    [class*="st-key-carta_"] li,
    [class*="st-key-carta_"] span {
        color: var(--cafe) !important;
    }
    [class*="st-key-carta_"] [data-testid="stLinkButton"] a {
        background: var(--papel);
        border: 2px solid var(--amarillo-borde);
        border-radius: 12px;
    }
    [class*="st-key-carta_"] [data-testid="stLinkButton"] a:hover {
        background: #FFFFFF;
        border-color: var(--terracota);
    }
    [class*="st-key-carta_"] [data-testid="stLinkButton"] a p {
        color: var(--cafe) !important;
        font-weight: 700;
    }

    .map-hint {
        background: #38271F;
        color: #FFF9ED;
        border: 2px solid #D6B77A;
        border-radius: 14px;
        padding: 15px 18px;
        margin-top: 18px;
        font-weight: 700;
    }
    .map-hint * { color: #FFF9ED !important; }
    .right-card {
        background: var(--papel);
        border: 1px solid var(--borde);
        border-left: 7px solid var(--terracota);
        border-radius: 16px;
        padding: 20px 22px;
        margin: 16px 0;
        box-shadow: 0 3px 10px rgba(56,39,31,.06);
    }
    .right-card h3 { margin: 0 0 12px 0; color: var(--terracota-oscuro); }
    .right-card h4 { margin: 14px 0 4px 0; font-size: 1rem; }
    .right-card p { margin: 0; line-height: 1.6; }
    .right-card ul { margin-top: 6px; margin-bottom: 0; }
    @media (max-width: 800px) {
        [data-testid="stMainBlockContainer"] {
            padding-top: 4rem;
        }
        [data-testid="stIFrame"] iframe,
        iframe {
            max-width: 100% !important;
        }
    }
    .module-card {
        background: var(--papel);
        border: 1px solid var(--borde);
        border-radius: 18px;
        padding: 18px;
        margin: 12px 0 22px 0;
    }
    .module-number {
        display: inline-block;
        background: var(--terracota);
        color: #FFFFFF;
        padding: 5px 11px;
        border-radius: 999px;
        font-size: .82rem;
        font-weight: 800;
        margin-bottom: 8px;
    }
    .pdf-note {
        background: #E9DDC5;
        border-left: 5px solid var(--oliva);
        border-radius: 8px;
        padding: 13px 16px;
        margin-top: 12px;
    }
    .fiction-label {
        display: inline-block;
        background: #F1D9A7;
        color: #38271F;
        border: 1px solid #8B6B35;
        border-radius: 8px;
        padding: 8px 12px;
        font-weight: 800;
        font-size: .9rem;
    }
    .character {
        background: var(--papel);
        border: 1px solid var(--borde);
        border-radius: 16px;
        padding: 17px;
        margin: 12px 0;
    }
    .character-name { font-weight: 800; font-size: 1.05rem; }
    .character-role { color: #5D5145; font-size: .9rem; }
    .character p { margin-bottom: 0; line-height: 1.55; }
    .notice {
        background: #E9DDC5;
        border: 1px solid var(--borde);
        border-radius: 14px;
        padding: 16px;
        margin: 14px 0;
    }
    a { color: #71351F !important; }
    a:focus, button:focus, input:focus {
        outline: 3px solid #1F5D78 !important;
        outline-offset: 3px !important;
    }
    button, [data-testid="stLinkButton"] a {
        min-height: 44px;
    }
    [data-testid="stCaptionContainer"] p { color: #514337; }
    @media (max-width: 640px) {
        [data-testid="stMainBlockContainer"] {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        .hero { border-radius: 14px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------
# FUNCIONES DE INTERFAZ
# ---------------------------------------------------------------------

def encabezado(etiqueta: str, titulo: str, descripcion: str = "") -> None:
    st.markdown(f'<div class="eyebrow">{html.escape(etiqueta)}</div>', unsafe_allow_html=True)
    st.title(titulo)
    if descripcion:
        st.write(descripcion)


def compartir_boton(texto: str, clave: str) -> None:
    """Usa compartir nativo si existe; si no, intenta copiar el enlace."""
    if st.button("↗ Compartir esta sección", key=f"share_{clave}"):
        components.html(
            """
            <script>
            (async () => {
              const url = window.parent.location.href;
              const title = window.parent.document.title || "Conoce tus Derechos";
              try {
                if (navigator.share) {
                  await navigator.share({title, text: "Recurso educativo", url});
                } else if (navigator.clipboard && window.isSecureContext) {
                  await navigator.clipboard.writeText(url);
                  window.parent.alert("Enlace copiado.");
                } else {
                  window.parent.prompt("Copia este enlace:", url);
                }
              } catch (e) {
                // La persona puede cancelar el menú de compartir.
              }
            })();
            </script>
            """,
            height=0,
        )


def tarjeta(titulo: str, texto: str, icono: str = "✦") -> None:
    st.markdown(
        f"""
        <div class="museum-card">
          <h3>{icono} {html.escape(titulo)}</h3>
          <p>{html.escape(texto)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def video_y_documento(video: dict) -> None:
    st.markdown(
        f'<div class="module-card"><h3>{html.escape(video["titulo"])}</h3></div>',
        unsafe_allow_html=True,
    )

    # Dominio youtube-nocookie.com: modo de privacidad mejorada de YouTube.
    embed_url = f"https://www.youtube-nocookie.com/embed/{video['youtube_id']}"
    components.iframe(embed_url, height=315, scrolling=False)

    pdf_url = REPO_RAW + video["pdf"]
    st.markdown(
        f"""
        <div class="pdf-note">
          <strong>Documento de apoyo: {html.escape(video["tema_pdf"])}</strong><br>
          Lee o consulta el PDF relacionado con esta sala.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.link_button(
        f"📄 Abrir {video['pdf']}",
        pdf_url,
        use_container_width=True,
    )
    with st.expander("Ver el documento aquí"):
        components.iframe(pdf_url, height=620, scrolling=True)


# ---------------------------------------------------------------------
# NAVEGACIÓN DEL MUSEO
# ---------------------------------------------------------------------

PAGINAS = [
    "Vestíbulo",
    "Mapa del museo",
    "Sala de derechos",
    "Galería audiovisual",
    "Sala de reflexión",
    "Biblioteca",
    "Información del proyecto",
]


def ir_a_sala(destino: str) -> None:
    st.session_state["pagina"] = destino


with st.sidebar:
    st.markdown("## 🏛️ Conoce tus Derechos")
    st.caption("MUSEO EDUCATIVO DIGITAL")
    st.markdown("### Menú de salas")
    pagina = st.radio(
        "Explora las salas",
        PAGINAS,
        key="pagina",
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Selecciona una sala para visitarla. Puedes cambiar de sección cuando quieras.")
    st.caption("🔒 No se solicitan datos personales ni se guardan respuestas.")

# ---------------------------------------------------------------------
# VESTÍBULO
# ---------------------------------------------------------------------

if pagina == "Vestíbulo":
    st.markdown(
        """
        <section class="hero">
          <div class="eyebrow" style="color:#F1D9A7">MUSEO EDUCATIVO DIGITAL</div>
          <h1>Conoce tus Derechos</h1>
          <p>Un espacio para aprender, explorar y conversar sobre los derechos
          de las personas de género no conforme en Puerto Rico.</p>
          <p><strong>La dignidad y los derechos no son piezas del pasado:
          son parte de nuestra vida presente.</strong></p>
        </section>
        """,
        unsafe_allow_html=True,
    )
    st.subheader("Bienvenida al recorrido")
    st.write(
        "Este museo reúne materiales audiovisuales, documentos y preguntas "
        "para apoyar el aprendizaje. No necesitas crear una cuenta ni completar "
        "las salas en un orden obligatorio."
    )
    c1, c2 = st.columns(2)
    with c1:
        tarjeta("Aprende", "Explora los temas y consulta los documentos de apoyo.", "📚")
        tarjeta("Reflexiona", "Lee un diálogo de ejemplo y considera distintas preguntas.", "💭")
    with c2:
        tarjeta("Consulta", "Encuentra los documentos disponibles en la biblioteca.", "📄")
        tarjeta("Cuida tu privacidad", "No hay registro, perfiles ni envío de comentarios.", "🔒")
    compartir_boton("Vestíbulo", "vestibulo")

# ---------------------------------------------------------------------
# MAPA
# ---------------------------------------------------------------------

elif pagina == "Mapa del museo":
    encabezado("Orientación", "Mapa del museo", "Toca o haz clic en una carta para entrar directamente a esa sala.")
    salas = [
        ("🚪  Vestíbulo", "Conoce el propósito del proyecto y cómo recorrerlo.", "Vestíbulo"),
        ("⚖️  Sala de derechos", "Explora cada tema en una carta con explicación y ejemplos.", "Sala de derechos"),
        ("🎬  Galería audiovisual", "Mira los siete videos y consulta cada PDF debajo.", "Galería audiovisual"),
        ("💭  Sala de reflexión", "Lee el diálogo de personajes ficticios y las preguntas guía.", "Sala de reflexión"),
        ("📚  Biblioteca", "Accede directamente a los siete documentos PDF.", "Biblioteca"),
        ("ℹ️  Información del proyecto", "Consulta privacidad, accesibilidad y alcance educativo.", "Información del proyecto"),
    ]
    columnas = st.columns(2)
    for indice, (titulo, descripcion, destino) in enumerate(salas):
        with columnas[indice % 2]:
            # La clave "mapa_N" permite estilizar cada carta en amarillo con CSS.
            st.button(
                f"{titulo}\n\n{descripcion}\n\nToca para entrar  →",
                key=f"mapa_{indice}",
                use_container_width=True,
                on_click=ir_a_sala,
                args=(destino,),
            )
    st.markdown(
        '<div class="map-hint">🧭 Puedes cambiar de sala en cualquier momento desde el menú lateral. '
        'También puedes regresar a este mapa para elegir otro espacio.</div>',
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------
# DERECHOS
# ---------------------------------------------------------------------

elif pagina == "Sala de derechos":
    encabezado(
        "Galería temática",
        "Derechos y protecciones",
        "Cada carta explica un tema, cómo puede manifestarse en la vida diaria y qué preguntas ayudan a reconocer posibles barreras.",
    )
    st.markdown(
        """
        <div class="notice">
        <strong>Importante:</strong> estas cartas ofrecen orientación educativa general.
        No afirman por sí solas el alcance de una ley específica ni sustituyen
        asesoría legal. Para decisiones concretas, verifica la legislación y las
        decisiones judiciales vigentes en fuentes oficiales.
        </div>
        """,
        unsafe_allow_html=True,
    )

    derechos = [
        {
            "titulo": "Dignidad y trato respetuoso",
            "que": "La dignidad reconoce que toda persona merece respeto y consideración. En el contexto de género, implica no humillar, ridiculizar ni deshumanizar a alguien por su identidad o expresión.",
            "ejemplos": "Usar el nombre y los pronombres que la persona comunica; evitar comentarios invasivos sobre su cuerpo; no exigir que explique o justifique su identidad para recibir un trato respetuoso.",
            "barrera": "Burlas, lenguaje degradante, exposición no consentida de información personal o trato que convierte la identidad de alguien en motivo de vergüenza.",
            "pasos": "Describe lo ocurrido con palabras concretas, identifica qué trato respetuoso solicitaste y considera buscar apoyo de una persona u organización de confianza.",
        },
        {
            "titulo": "Igualdad y protección frente al discrimen",
            "que": "La igualdad parte de que las personas deben poder participar y acceder a servicios sin recibir un trato perjudicial por características personales. La evaluación legal de un caso depende del contexto y de las normas aplicables.",
            "ejemplos": "Que una persona pueda solicitar un servicio, participar en una actividad o ser considerada para una oportunidad sin que se le excluya mediante estereotipos sobre su género.",
            "barrera": "Reglas aplicadas de manera desigual, exclusiones sin explicación clara, comentarios estereotipados o requisitos que se usan para señalar a una persona.",
            "pasos": "Anota la fecha, el lugar, la decisión comunicada y las razones ofrecidas. Guarda documentos pertinentes de forma segura y busca orientación sobre las protecciones aplicables.",
        },
        {
            "titulo": "Acceso a la justicia",
            "que": "Se refiere a la posibilidad de conocer las opciones disponibles, recibir orientación, presentar una queja o reclamación cuando corresponda y ser escuchade mediante procedimientos justos.",
            "ejemplos": "Poder pedir información sobre un procedimiento, entender los pasos y plazos, conocer qué documentos se necesitan y solicitar acomodos de comunicación cuando estén disponibles.",
            "barrera": "Información confusa, formularios inaccesibles, miedo a recibir un trato irrespetuoso, falta de orientación o dificultad para identificar la entidad adecuada.",
            "pasos": "Pide que expliquen el procedimiento y los plazos por escrito. Busca asistencia legal o comunitaria cualificada si no sabes qué vía corresponde.",
        },
        {
            "titulo": "Educación",
            "que": "La educación es un espacio de aprendizaje y participación. Un entorno educativo respetuoso procura que el estudiantado pueda aprender sin hostigamiento, humillación ni exclusión.",
            "ejemplos": "Acceso a materiales, actividades y servicios educativos; reglas claras contra el acoso; trato respetuoso en la comunicación cotidiana.",
            "barrera": "Hostigamiento, exclusión de actividades, divulgación innecesaria de información personal o falta de respuesta ante situaciones que afectan el aprendizaje.",
            "pasos": "Identifica la política institucional aplicable, registra incidentes relevantes y pregunta cuál es el proceso confidencial para solicitar apoyo o presentar una preocupación.",
        },
        {
            "titulo": "Información",
            "que": "Contar con información clara permite conocer opciones, entender procedimientos y tomar decisiones informadas. La información debe presentarse en lenguaje comprensible y en formatos accesibles siempre que sea posible.",
            "ejemplos": "Explicaciones sencillas de requisitos, acceso a documentos pertinentes y orientación sobre dónde verificar una norma o una política.",
            "barrera": "Información desactualizada, lenguaje excesivamente técnico, documentos inaccesibles o ausencia de instrucciones sobre los próximos pasos.",
            "pasos": "Comprueba la fecha y la fuente del documento. Da prioridad a textos oficiales y solicita una explicación o formato accesible si lo necesitas.",
        },
        {
            "titulo": "Opinión y participación política",
            "que": "La participación cívica incluye expresar ideas, dialogar sobre asuntos públicos y participar en procesos comunitarios y políticos. El alcance de las protecciones concretas depende del contexto y de la normativa aplicable.",
            "ejemplos": "Compartir una opinión, participar en una reunión comunitaria, debatir políticas públicas o apoyar iniciativas sin ser objeto de intimidación por expresar una postura.",
            "barrera": "Amenazas, hostigamiento, censura informal o presión para ocultar una opinión mediante intimidación.",
            "pasos": "Distingue entre desacuerdo y amenaza. Conserva evidencia de incidentes preocupantes y busca orientación si tu seguridad o participación está en riesgo.",
        },
        {
            "titulo": "Trabajo",
            "que": "El trabajo es un ámbito importante para la autonomía y la participación social. Un entorno laboral respetuoso requiere procesos claros y un trato profesional, sin humillación ni hostigamiento.",
            "ejemplos": "Procesos de contratación transparentes, comunicación respetuosa, criterios de evaluación relacionados con el trabajo y mecanismos para atender preocupaciones.",
            "barrera": "Comentarios degradantes, trato desigual, hostigamiento, divulgación innecesaria de información personal o decisiones laborales sin explicación.",
            "pasos": "Conserva comunicaciones y documentos relevantes, revisa las políticas internas y busca orientación sobre las leyes y los procedimientos aplicables a tu situación.",
        },
    ]

    for item in derechos:
        st.markdown(
            f"""
            <article class="right-card">
              <h3>⚖️ {html.escape(item['titulo'])}</h3>
              <h4>¿Qué significa?</h4>
              <p>{html.escape(item['que'])}</p>
              <h4>Ejemplos en la vida diaria</h4>
              <p>{html.escape(item['ejemplos'])}</p>
              <h4>¿Qué podría ser una barrera?</h4>
              <p>{html.escape(item['barrera'].lstrip())}</p>
              <h4>¿Cómo orientarte?</h4>
              <p>{html.escape(item['pasos'])}</p>
            </article>
            """,
            unsafe_allow_html=True,
        )
    st.caption(
        "Las explicaciones son educativas y generales; no constituyen una determinación "
        "legal sobre un caso particular. Verifica siempre la fuente y vigencia de cualquier norma."
    )

# ---------------------------------------------------------------------
# GALERÍA AUDIOVISUAL
# ---------------------------------------------------------------------

elif pagina == "Galería audiovisual":
    encabezado(
        "Exhibición principal",
        "Galería audiovisual",
        "Mira cada video y encontrarás el documento de apoyo justo debajo.",
    )
    st.markdown(
        '<div class="notice">Los títulos descriptivos pueden sustituirse por los títulos reales '
        'de cada video. La correspondencia de los PDF con los videos está configurada '
        'provisionalmente según el orden de los archivos.</div>',
        unsafe_allow_html=True,
    )
    for video in VIDEOS:
        video_y_documento(video)
        st.divider()
    compartir_boton("Galería audiovisual", "videos")

# ---------------------------------------------------------------------
# SALA DE REFLEXIÓN / FORO DEMOSTRATIVO
# ---------------------------------------------------------------------

elif pagina == "Sala de reflexión":
    encabezado(
        "Diálogo guiado",
        "Sala de reflexión",
        "Una conversación de muestra para abrir preguntas y pensar colectivamente.",
    )
    st.markdown(
        """
        <div class="fiction-label">⚠ PERSONAJES Y MENSAJES COMPLETAMENTE FICTICIOS</div>
        <div class="notice">
        Este diálogo fue escrito para ilustrar una conversación respetuosa.
        No representa publicaciones de visitantes, testimonios ni experiencias
        reales. Los personajes no son personas usuarias de la aplicación.
        </div>
        """,
        unsafe_allow_html=True,
    )
    for persona in PERSONAJES:
        st.markdown(
            f"""
            <div class="character">
              <div class="character-name">{html.escape(persona['nombre'])}</div>
              <div class="character-role">Personaje ficticio · Pronombres: {html.escape(persona['pronombres'])}</div>
              <p>{html.escape(persona['texto'])}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.subheader("Preguntas para reflexionar")
    preguntas = [
        "¿Qué significa que una institución trate a cada persona con dignidad?",
        "¿Cómo podemos compartir información sobre derechos sin difundir datos incorrectos?",
        "¿Qué diferencia hay entre escuchar para apoyar y asumir lo que otra persona necesita?",
        "¿Dónde podríamos buscar orientación confiable ante una situación de discrimen?",
    ]
    for i, pregunta in enumerate(preguntas, start=1):
        st.markdown(f"**{i}.** {pregunta}")
    st.caption(
        "No hay caja de comentarios ni botón de publicar. Tus reflexiones no se envían "
        "ni se almacenan en esta aplicación."
    )
    compartir_boton("Sala de reflexión", "reflexion")

# ---------------------------------------------------------------------
# BIBLIOTECA
# ---------------------------------------------------------------------

elif pagina == "Biblioteca":
    encabezado("Archivo documental", "Biblioteca", "Los siete PDF disponibles en el repositorio del proyecto.")
    for video in VIDEOS:
        # Cada documento va en una carta amarilla (clave "carta_...").
        with st.container(key=f"carta_biblioteca_{video['numero']}"):
            st.markdown(f"**{video['tema_pdf']}**")
            st.link_button(
                f"📄 Abrir {video['pdf']}",
                REPO_RAW + video["pdf"],
                use_container_width=True,
            )
    st.caption(
        "Los documentos se alojan en GitHub. La disponibilidad depende del acceso "
        "a internet y del servicio externo."
    )

# ---------------------------------------------------------------------
# INFORMACIÓN / PRIVACIDAD
# ---------------------------------------------------------------------

elif pagina == "Información del proyecto":
    encabezado("Transparencia", "Información del proyecto")

    with st.container(key="carta_info_proposito"):
        st.subheader("Propósito")
        st.write(
            "Recurso educativo sobre derechos de las personas de género no conforme "
            "en Puerto Rico. Su contenido busca facilitar el aprendizaje y la reflexión."
        )

    with st.container(key="carta_info_privacidad"):
        st.subheader("Privacidad")
        st.markdown(
            """
            - No se solicita nombre, correo, cuenta ni ubicación.
            - No hay formularios para publicar ni enviar respuestas.
            - No se guardan perfiles, comentarios, progreso ni historial dentro de la app.
            - La aplicación no incorpora analítica de comportamiento.
            - Los videos se cargan desde YouTube y los PDF desde GitHub. Esos servicios
              externos pueden procesar información técnica de conexión. El modo de
              privacidad mejorada de YouTube reduce ciertos usos de datos, pero no
              garantiza que no exista procesamiento por terceros.
            """
        )

    with st.container(key="carta_info_accesibilidad"):
        st.subheader("Accesibilidad")
        st.markdown(
            """
            - Diseño adaptable a pantallas pequeñas y grandes.
            - Texto de tamaño legible y contraste alto.
            - Navegación por el menú lateral.
            - Los videos dependen de las funciones de subtítulos disponibles en YouTube.
            - Los PDF pueden tener barreras de accesibilidad si sus documentos originales
              no están etiquetados o no incluyen texto seleccionable.
            """
        )

    with st.container(key="carta_info_alcance"):
        st.subheader("Alcance")
        st.markdown(
            "⚠️ **Este recurso es educativo y no constituye asesoría legal.** "
            "Verifica las leyes, reglamentos y decisiones judiciales en sus fuentes oficiales."
        )

    st.caption("Proyecto educativo · Puerto Rico")
