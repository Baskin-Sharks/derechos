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
    "main/Imagenes/"
)

# Los videos se mantienen en el orden proporcionado por el equipo.
VIDEOS = [
    {
        "numero": 1,
        "youtube_id": "rMizWVmnEZA",
        "titulo": "Derecho a tener derechos",
        "pdf": "Derecho-FINAL.pdf",
        "tema_pdf": "Derechos",
    },
    {
        "numero": 2,
        "youtube_id": "fMN7G4piQV0",
        "titulo": "Derecho a la educación",
        "pdf": "Educacion-FINAL.pdf",
        "tema_pdf": "Educación",
    },
    {
        "numero": 3,
        "youtube_id": "1ZD-S44Y36E",
        "titulo": "Derecho al acceso a la información",
        "pdf": "Informacion-FINAL.pdf",
        "tema_pdf": "Información",
    },
    {
        "numero": 4,
        "youtube_id": "KL3BpPgW2FY",
        "titulo": "Derecho a la participación política",
        "pdf": "Opinion-Politica-FINAL.pdf",
        "tema_pdf": "Opinión política",
    },
    {
        "numero": 5,
        "youtube_id": "YurWptHGE5M",
        "titulo": "Derecho al acceso a la justicia",
        "pdf": "Acceso-Justicia-FINAL.pdf",
        "tema_pdf": "Acceso a la justicia",
    },
    {
        "numero": 6,
        "youtube_id": "p4gJn6G36VM",
        "titulo": "Derecho al trabajo",
        "pdf": "Trabajo-FINAL.pdf",
        "tema_pdf": "Trabajo",
    },
    {
        "numero": 7,
        "youtube_id": "yTGCsf9OpmA",
        "titulo": "Derecho a la dignidad",
        "pdf": "Dignidad-FINAL.pdf",
        "tema_pdf": "Dignidad",
    },
]

# IMPORTANTE:
# Los PDF se enlazan según el tema indicado en sus nombres de archivo.
# Su contenido interno aún debe revisarse antes de confirmar el pareo temático.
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
    }
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: var(--crema);
        color: var(--cafe);
    }
    [data-testid="stHeader"] { background: transparent; }
    /* Mantener la estructura nativa de Streamlit para que el menú
       hamburguesa no desaparezca en escritorio ni en móviles. */
    [data-testid="stHeader"] {
        position: relative !important;
        z-index: 100000 !important;
        background: transparent !important;
    }
    [data-testid="stAppViewContainer"] {
        min-width: 0 !important;
    }
    [data-testid="stMain"] {
        min-width: 0 !important;
        width: 100% !important;
    }
    [data-testid="stSidebar"] {
        width: 19rem !important;
        min-width: 19rem !important;
        max-width: min(19rem, 86vw) !important;
        height: 100dvh !important;
        overflow-y: auto !important;
        background: #65301F !important;
        border-right: 4px solid #D6B77A !important;
        box-shadow: 8px 0 24px rgba(56,39,31,.18);
    }
    /* Control nativo de abrir el menú cuando el sidebar está cerrado. */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="stSidebarCollapsedControl"] button {
        position: relative !important;
        z-index: 100001 !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        min-width: 44px !important;
        min-height: 44px !important;
    }
    [data-testid="stSidebarCollapsedControl"] button {
        background: #65301F !important;
        color: #FFF9ED !important;
        border: 2px solid #D6B77A !important;
        border-radius: 10px !important;
        box-shadow: 0 2px 8px rgba(0,0,0,.18);
    }
    [data-testid="stSidebarCollapseButton"] {
        min-width: 44px !important;
        min-height: 44px !important;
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
    .map-card-button div[data-testid="stButton"] button {
        width: 100%;
        min-height: 142px;
        height: 100%;
        white-space: pre-wrap;
        text-align: left;
        display: block;
        padding: 18px 20px;
        border-radius: 18px;
        border: 2px solid var(--borde);
        background: #E9DDC5;
        color: var(--cafe);
        font-size: 1rem;
        font-weight: 650;
        box-shadow: 0 3px 0 rgba(56,39,31,.08);
    }
    .map-card-button div[data-testid="stButton"] button:hover {
        border-color: var(--terracota);
        background: #E2D2B4;
        color: var(--terracota-oscuro);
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
        [data-testid="stSidebar"] {
            width: min(86vw, 19rem) !important;
            min-width: min(86vw, 19rem) !important;
            max-width: min(86vw, 19rem) !important;
            height: 100dvh !important;
        }
        [data-testid="stMain"] {
            width: 100% !important;
            min-width: 0 !important;
        }
        [data-testid="stMainBlockContainer"] {
            padding-top: 3.5rem;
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
            st.markdown('<div class="map-card-button">', unsafe_allow_html=True)
            st.button(
                f"{titulo}\n\n{descripcion}\n\nToca para entrar  →",
                key=f"mapa_{indice}",
                use_container_width=True,
                on_click=ir_a_sala,
                args=(destino,),
            )
            st.markdown('</div>', unsafe_allow_html=True)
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
            "barrera": " burlas, lenguaje degradante, exposición no consentida de información personal o trato que convierte la identidad de alguien en motivo de vergüenza.",
            "pasos": "Describe lo ocurrido con palabras concretas, identifica qué trato respetuoso solicitaste y considera buscar apoyo de una persona u organización de confianza."
        },
        {
            "titulo": "Igualdad y protección frente al discrimen",
            "que": "La igualdad parte de que las personas deben poder participar y acceder a servicios sin recibir un trato perjudicial por características personales. La evaluación legal de un caso depende del contexto y de las normas aplicables.",
            "ejemplos": "Que una persona pueda solicitar un servicio, participar en una actividad o ser considerada para una oportunidad sin que se le excluya mediante estereotipos sobre su género.",
            "barrera": "Reglas aplicadas de manera desigual, exclusiones sin explicación clara, comentarios estereotipados o requisitos que se usan para señalar a una persona.",
            "pasos": "Anota la fecha, el lugar, la decisión comunicada y las razones ofrecidas. Guarda documentos pertinentes de forma segura y busca orientación sobre las protecciones aplicables."
        },
        {
            "titulo": "Acceso a la justicia",
            "que": "Se refiere a la posibilidad de conocer las opciones disponibles, recibir orientación, presentar una queja o reclamación cuando corresponda y ser escuchade mediante procedimientos justos.",
            "ejemplos": "Poder pedir información sobre un procedimiento, entender los pasos y plazos, conocer qué documentos se necesitan y solicitar acomodos de comunicación cuando estén disponibles.",
            "barrera": "Información confusa, formularios inaccesibles, miedo a recibir un trato irrespetuoso, falta de orientación o dificultad para identificar la entidad adecuada.",
            "pasos": "Pide que expliquen el procedimiento y los plazos por escrito. Busca asistencia legal o comunitaria cualificada si no sabes qué vía corresponde."
        },
        {
            "titulo": "Educación",
            "que": "La educación es un espacio de aprendizaje y participación. Un entorno educativo respetuoso procura que el estudiantado pueda aprender sin hostigamiento, humillación ni exclusión.",
            "ejemplos": "Acceso a materiales, actividades y servicios educativos; reglas claras contra el acoso; trato respetuoso en la comunicación cotidiana.",
            "barrera": "Hostigamiento, exclusión de actividades, divulgación innecesaria de información personal o falta de respuesta ante situaciones que afectan el aprendizaje.",
            "pasos": "Identifica la política institucional aplicable, registra incidentes relevantes y pregunta cuál es el proceso confidencial para solicitar apoyo o presentar una preocupación."
        },
        {
            "titulo": "Información",
            "que": "Contar con información clara permite conocer opciones, entender procedimientos y tomar decisiones informadas. La información debe presentarse en lenguaje comprensible y en formatos accesibles siempre que sea posible.",
            "ejemplos": "Explicaciones sencillas de requisitos, acceso a documentos pertinentes y orientación sobre dónde verificar una norma o una política.",
            "barrera": "Información desactualizada, lenguaje excesivamente técnico, documentos inaccesibles o ausencia de instrucciones sobre los próximos pasos.",
            "pasos": "Comprueba la fecha y la fuente del documento. Da prioridad a textos oficiales y solicita una explicación o formato accesible si lo necesitas."
        },
        {
            "titulo": "Opinión y participación política",
            "que": "La participación cívica incluye expresar ideas, dialogar sobre asuntos públicos y participar en procesos comunitarios y políticos. El alcance de las protecciones concretas depende del contexto y de la normativa aplicable.",
            "ejemplos": "Compartir una opinión, participar en una reunión comunitaria, debatir políticas públicas o apoyar iniciativas sin ser objeto de intimidación por expresar una postura.",
            "barrera": "Amenazas, hostigamiento, censura informal o presión para ocultar una opinión mediante intimidación.",
            "pasos": "Distingue entre desacuerdo y amenaza. Conserva evidencia de incidentes preocupantes y busca orientación si tu seguridad o participación está en riesgo."
        },
        {
            "titulo": "Trabajo",
            "que": "El trabajo es un ámbito importante para la autonomía y la participación social. Un entorno laboral respetuoso requiere procesos claros y un trato profesional, sin humillación ni hostigamiento.",
            "ejemplos": "Procesos de contratación transparentes, comunicación respetuosa, criterios de evaluación relacionados con el trabajo y mecanismos para atender preocupaciones.",
            "barrera": "Comentarios degradantes, trato desigual, hostigamiento, divulgación innecesaria de información personal o decisiones laborales sin explicación.",
            "pasos": "Conserva comunicaciones y documentos relevantes, revisa las políticas internas y busca orientación sobre las leyes y los procedimientos aplicables a tu situación."
        },
    ]

    # Hotspots accesibles: botones nativos, sin JavaScript ni páginas nuevas.
    st.markdown("### Explora los puntos interactivos")
    st.caption("Selecciona un tema. Su explicación aparecerá aquí mismo, sin salir de esta sala.")

    # Relación explícita entre cada tema y el video/PDF correspondiente.
    video_por_tema = {
        "Dignidad y trato respetuoso": 6,
        "Acceso a la justicia": 4,
        "Educación": 1,
        "Información": 2,
        "Opinión y participación política": 3,
        "Trabajo": 5,
    }

    if "derecho_seleccionado" not in st.session_state:
        st.session_state["derecho_seleccionado"] = 0

    columnas_hotspots = st.columns(3)
    for indice, item in enumerate(derechos):
        with columnas_hotspots[indice % 3]:
            st.markdown('<div class="map-card-button">', unsafe_allow_html=True)
            st.button(
                f"● {indice + 1:02d}  {item['titulo']}",
                key=f"hotspot_derecho_{indice}",
                use_container_width=True,
                type="primary" if st.session_state["derecho_seleccionado"] == indice else "secondary",
                on_click=lambda i=indice: st.session_state.update({"derecho_seleccionado": i}),
            )
            st.markdown("</div>", unsafe_allow_html=True)

    seleccionado = derechos[st.session_state["derecho_seleccionado"]]
    st.markdown(
        f"""
        <article class="right-card">
          <h3>✦ {html.escape(seleccionado['titulo'])}</h3>
          <h4>¿Qué significa?</h4>
          <p>{html.escape(seleccionado['que'])}</p>
          <h4>Ejemplos en la vida diaria</h4>
          <p>{html.escape(seleccionado['ejemplos'])}</p>
          <h4>¿Qué podría ser una barrera?</h4>
          <p>{html.escape(seleccionado['barrera'].lstrip())}</p>
          <h4>¿Cómo orientarte?</h4>
          <p>{html.escape(seleccionado['pasos'])}</p>
        </article>
        """,
        unsafe_allow_html=True,
    )

    numero_video = video_por_tema.get(seleccionado["titulo"])
    if numero_video is not None:
        recurso = VIDEOS[numero_video]
        enlace_video = f"https://www.youtube.com/watch?v={recurso['youtube_id']}"
        enlace_pdf = REPO_RAW + recurso["pdf"]
        col_video, col_pdf = st.columns(2)
        with col_video:
            st.link_button("▶ Ver video relacionado", enlace_video, use_container_width=True)
        with col_pdf:
            st.link_button("📄 Consultar PDF", enlace_pdf, use_container_width=True)
    else:
        st.info("Este tema es complementario y no tiene un video o PDF independiente asignado en la colección actual.")

    st.caption("Puedes seleccionar otro punto cuando quieras. No se registra ni almacena tu selección.")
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
        '<div class="notice">Los títulos de los videos fueron provistos para este proyecto. '
        'Los documentos se enlazan por el tema indicado en el nombre de cada PDF; '
        'su contenido interno aún requiere revisión.</div>',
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
