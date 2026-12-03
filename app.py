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
        "titulo": "Video 1",
        "pdf": "Acceso-Justicia-FINAL.pdf",
        "tema_pdf": "Acceso a la justicia",
    },
    {
        "numero": 2,
        "youtube_id": "fMN7G4piQV0",
        "titulo": "Video 2",
        "pdf": "Derecho-FINAL.pdf",
        "tema_pdf": "Derechos",
    },
    {
        "numero": 3,
        "youtube_id": "1ZD-S44Y36E",
        "titulo": "Video 3",
        "pdf": "Dignidad-FINAL.pdf",
        "tema_pdf": "Dignidad",
    },
    {
        "numero": 4,
        "youtube_id": "KL3BpPgW2FY",
        "titulo": "Video 4",
        "pdf": "Educacion-FINAL.pdf",
        "tema_pdf": "Educación",
    },
    {
        "numero": 5,
        "youtube_id": "YurWptHGE5M",
        "titulo": "Video 5",
        "pdf": "Informacion-FINAL.pdf",
        "tema_pdf": "Información",
    },
    {
        "numero": 6,
        "youtube_id": "p4gJn6G36VM",
        "titulo": "Video 6",
        "pdf": "Opinion-Politica-FINAL.pdf",
        "tema_pdf": "Opinión política",
    },
    {
        "numero": 7,
        "youtube_id": "yTGCsf9OpmA",
        "titulo": "Video 7",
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
    initial_sidebar_state="expanded",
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
    }
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: var(--crema);
        color: var(--cafe);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] {
        background: #E9DDC5;
        border-right: 1px solid var(--borde);
    }
    [data-testid="stSidebar"] * { color: var(--cafe); }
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
    numero = video["numero"]
    st.markdown(
        f'<div class="module-card"><span class="module-number">SALA {numero:02d}</span>'
        f'<h3>{html.escape(video["titulo"])}</h3></div>',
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

with st.sidebar:
    st.markdown("## 🏛️ Conoce tus Derechos")
    st.caption("Museo educativo digital")
    pagina = st.radio("Explora las salas", PAGINAS, label_visibility="collapsed")
    st.divider()
    st.caption("Un recorrido educativo. Puedes visitar las salas en cualquier orden.")
    st.caption("No se solicitan datos personales ni se guardan respuestas.")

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
    encabezado("Orientación", "Mapa del museo", "Escoge una sala según el tema que quieras explorar.")
    salas = [
        ("01 · Vestíbulo", "Conoce el propósito del proyecto y cómo recorrerlo."),
        ("02 · Sala de derechos", "Consulta información introductoria sobre derechos y protecciones."),
        ("03 · Galería audiovisual", "Siete videos con sus documentos de apoyo debajo."),
        ("04 · Sala de reflexión", "Diálogo ficticio y preguntas para pensar, sin enviar respuestas."),
        ("05 · Biblioteca", "Acceso directo a los siete documentos PDF."),
        ("06 · Información", "Privacidad, alcance educativo y accesibilidad."),
    ]
    for titulo, descripcion in salas:
        tarjeta(titulo, descripcion, "🏛️")
    st.info("Puedes cambiar de sala en cualquier momento desde el menú lateral.")

# ---------------------------------------------------------------------
# DERECHOS
# ---------------------------------------------------------------------

elif pagina == "Sala de derechos":
    encabezado(
        "Galería temática",
        "Derechos y protecciones",
        "Una introducción educativa. Consulta siempre las fuentes oficiales y la información legal vigente.",
    )
    st.markdown(
        """
        <div class="notice">
        <strong>Nota importante:</strong> esta sección no sustituye asesoría legal.
        La aplicación no debe presentar como vigente una norma o interpretación
        sin revisar su texto oficial, fecha y posibles decisiones judiciales posteriores.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.subheader("Temas para explorar")
    tarjeta("Dignidad e igualdad", "La dignidad humana y el trato respetuoso son principios centrales al hablar de derechos.")
    tarjeta("Acceso a la justicia", "La posibilidad de buscar orientación, presentar situaciones y acceder a procesos justos.")
    tarjeta("Educación e información", "El acceso a información clara y a entornos educativos respetuosos.")
    tarjeta("Trabajo", "La protección frente al discrimen y el trato digno en el entorno laboral.")
    tarjeta("Identidad y expresión", "La importancia de respetar cómo cada persona nombra y expresa su identidad.")
    st.caption("Añade aquí únicamente afirmaciones legales que hayan sido verificadas con fuentes primarias.")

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
    st.subheader("Propósito")
    st.write(
        "Recurso educativo sobre derechos de las personas de género no conforme "
        "en Puerto Rico. Su contenido busca facilitar el aprendizaje y la reflexión."
    )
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
    st.subheader("Alcance")
    st.warning(
        "Este recurso es educativo y no constituye asesoría legal. "
        "Verifica las leyes, reglamentos y decisiones judiciales en sus fuentes oficiales."
    )
    st.caption("Proyecto educativo · Puerto Rico")
