"""
Conoce tus Derechos — Museo educativo digital
Aplicación educativa en Streamlit.

Ejecutar:
    pip install -r requirements.txt
    streamlit run app.py

Privacidad:
- No hay cuentas, formularios, comentarios enviados ni almacenamiento de visitantes.
- El foro contiene únicamente diálogos de muestra con personajes ficticios.
- Los videos se incrustan mediante YouTube Privacy Enhanced Mode. YouTube y GitHub
  pueden procesar datos técnicos cuando se accede a contenido externo.
"""

import html
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Conoce tus Derechos | Museo educativo",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

REPO_RAW = "https://raw.githubusercontent.com/Baskin-Sharks/derechos/main/Imagenes/"

VIDEOS = [
    {"numero": 1, "youtube_id": "rMizWVmnEZA", "titulo": "Derecho a tener derechos",
     "pdf": "Derecho-FINAL.pdf", "tema_pdf": "Derechos"},
    {"numero": 2, "youtube_id": "fMN7G4piQV0", "titulo": "Derecho a la educación",
     "pdf": "Educacion-FINAL.pdf", "tema_pdf": "Educación"},
    {"numero": 3, "youtube_id": "1ZD-S44Y36E", "titulo": "Derecho al acceso a la información",
     "pdf": "Informacion-FINAL.pdf", "tema_pdf": "Información"},
    {"numero": 4, "youtube_id": "KL3BpPgW2FY", "titulo": "Derecho a la participación política",
     "pdf": "Opinion-Politica-FINAL.pdf", "tema_pdf": "Opinión política"},
    {"numero": 5, "youtube_id": "YurWptHGE5M", "titulo": "Derecho al acceso a la justicia",
     "pdf": "Acceso-Justicia-FINAL.pdf", "tema_pdf": "Acceso a la justicia"},
    {"numero": 6, "youtube_id": "p4gJn6G36VM", "titulo": "Derecho al trabajo",
     "pdf": "Trabajo-FINAL.pdf", "tema_pdf": "Trabajo"},
    {"numero": 7, "youtube_id": "yTGCsf9OpmA", "titulo": "Derecho a la dignidad",
     "pdf": "Dignidad-FINAL.pdf", "tema_pdf": "Dignidad"},
]

# Las descripciones son educativas y generales; no constituyen asesoría legal.
DERECHOS = [
    {
        "titulo": "Derecho a tener derechos", "icono": "⚖️",
        "resumen": "Todas las personas tienen derechos y deben poder ejercerlos sin discriminación.",
        "que": "Los derechos humanos corresponden a todas las personas. La identidad o expresión de género no debe utilizarse para negar la dignidad ni el reconocimiento de una persona.",
        "ejemplos": "Recibir un trato respetuoso, conocer las protecciones disponibles y acceder a servicios sin humillación.",
        "barrera": "Negar un servicio, ridiculizar a alguien o tratar su identidad como motivo para excluirle.",
        "pasos": "Identifica lo ocurrido, conserva documentos pertinentes de forma segura y busca orientación cualificada."
    },
    {
        "titulo": "Derecho a la educación", "icono": "📚",
        "resumen": "Acceder a espacios educativos inclusivos, seguros y respetuosos.",
        "que": "La educación es un espacio de aprendizaje y participación. Un entorno respetuoso procura que el estudiantado pueda aprender sin hostigamiento ni exclusión.",
        "ejemplos": "Acceso a materiales, actividades y servicios educativos; reglas claras contra el acoso y trato respetuoso.",
        "barrera": "Hostigamiento, exclusión de actividades o divulgación innecesaria de información personal.",
        "pasos": "Identifica la política institucional, registra incidentes relevantes y pregunta por los procesos de apoyo."
    },
    {
        "titulo": "Derecho al acceso a la información", "icono": "ℹ️",
        "resumen": "Encontrar información clara, confiable y accesible para tomar decisiones.",
        "que": "La información comprensible permite conocer opciones, entender procedimientos y tomar decisiones informadas.",
        "ejemplos": "Explicaciones sencillas de requisitos, acceso a documentos pertinentes y orientación sobre fuentes oficiales.",
        "barrera": "Información desactualizada, lenguaje excesivamente técnico o documentos inaccesibles.",
        "pasos": "Comprueba la fecha y la fuente. Da prioridad a textos oficiales y solicita formatos accesibles cuando los necesites."
    },
    {
        "titulo": "Derecho a la participación política", "icono": "🗳️",
        "resumen": "Expresar ideas y participar en asuntos públicos y comunitarios.",
        "que": "La participación cívica incluye expresar ideas, dialogar sobre asuntos públicos y participar en procesos comunitarios y políticos.",
        "ejemplos": "Compartir opiniones, participar en reuniones comunitarias o debatir políticas públicas.",
        "barrera": "Amenazas, hostigamiento o presión intimidatoria para ocultar una opinión.",
        "pasos": "Distingue entre desacuerdo y amenaza, conserva evidencia de incidentes preocupantes y busca orientación si tu seguridad está en riesgo."
    },
    {
        "titulo": "Derecho al acceso a la justicia", "icono": "🏛️",
        "resumen": "Conocer opciones, recibir orientación y acudir a procedimientos justos.",
        "que": "El acceso a la justicia comprende la posibilidad de conocer opciones, presentar una reclamación cuando corresponda y ser escuchade mediante procedimientos justos.",
        "ejemplos": "Entender los pasos y plazos, conocer qué documentos se necesitan y solicitar acomodos de comunicación.",
        "barrera": "Información confusa, formularios inaccesibles o dificultad para identificar la entidad adecuada.",
        "pasos": "Solicita que expliquen el procedimiento y los plazos por escrito. Busca asistencia legal o comunitaria cualificada."
    },
    {
        "titulo": "Derecho al trabajo", "icono": "💼",
        "resumen": "Participar en un entorno laboral respetuoso y libre de hostigamiento.",
        "que": "El trabajo es un ámbito importante para la autonomía y la participación social. Un entorno respetuoso requiere procesos claros y trato profesional.",
        "ejemplos": "Procesos de contratación transparentes, criterios de evaluación relacionados con el trabajo y mecanismos para atender preocupaciones.",
        "barrera": "Comentarios degradantes, hostigamiento o decisiones laborales sin explicación.",
        "pasos": "Conserva comunicaciones y documentos relevantes, revisa las políticas internas y busca orientación sobre las normas aplicables."
    },
    {
        "titulo": "Derecho a la dignidad", "icono": "💛",
        "resumen": "Toda persona merece respeto, consideración y un trato que reconozca su humanidad.",
        "que": "La dignidad implica no humillar, ridiculizar ni deshumanizar a alguien por su identidad o expresión.",
        "ejemplos": "Usar el nombre y los pronombres comunicados, evitar comentarios invasivos y respetar la privacidad.",
        "barrera": "Burlas, lenguaje degradante, exposición no consentida de información personal o trato humillante.",
        "pasos": "Describe lo ocurrido con palabras concretas e identifica qué trato respetuoso solicitaste. Considera buscar apoyo de confianza."
    },
]

PERSONAJES = [
    {"nombre": "Alex Rivera", "pronombres": "elle",
     "texto": "Cuando una institución no conoce bien nuestros derechos, ¿qué recursos educativos podemos compartir para que más personas sepan dónde buscar orientación?"},
    {"nombre": "Mar Solís", "pronombres": "ella",
     "texto": "A mí me parece importante explicar los derechos con palabras claras. La información debe ser accesible, respetuosa y fácil de encontrar."},
    {"nombre": "Noa Vélez", "pronombres": "elle",
     "texto": "También debemos distinguir entre información educativa y asesoría legal. Si una situación es urgente, conviene acudir a una organización o profesional cualificado."},
    {"nombre": "Cris Santiago", "pronombres": "él",
     "texto": "¿Cómo podemos apoyar a alguien sin asumir qué necesita? Escuchar, respetar su identidad y preguntarle qué apoyo desea puede ser un buen comienzo."},
]

PAGINAS = [
    "Vestíbulo", "Mapa del museo", "Sala de derechos", "Galería audiovisual",
    "Sala de reflexión", "Biblioteca", "Información del proyecto"
]

st.markdown("""
<style>
:root { --crema:#F5EEDC; --papel:#FFF9ED; --cafe:#38271F;
--terracota:#87452F; --borde:#C9B99B; }
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"] {
 background:var(--crema); color:var(--cafe); }
/* Encabezado y botón hamburguesa: siempre visibles y alineados a la derecha. */
[data-testid="stHeader"] {
 position:relative!important; z-index:100000!important; background:transparent!important;
}
[data-testid="stSidebarCollapsedControl"] {
 position:fixed!important; top:.65rem!important; right:1rem!important; left:auto!important;
 z-index:100001!important; visibility:visible!important; opacity:1!important;
 pointer-events:auto!important;
}
[data-testid="stSidebarCollapsedControl"] button,
[data-testid="stSidebarCollapseButton"] button {
 min-width:44px!important; min-height:44px!important; border-radius:10px!important;
 background:#65301F!important; color:#FFF9ED!important; border:2px solid #D6B77A!important;
 box-shadow:0 2px 8px rgba(0,0,0,.18)!important;
}
/* Panel lateral a la derecha, tanto al abrir como al cerrar. */
[data-testid="stSidebar"] {
 position:fixed!important; left:auto!important; right:0!important;
 background:#65301F!important; border-right:0!important;
 border-left:4px solid #D6B77A!important;
}
[data-testid="stSidebar"] * { color:#FFF9ED!important; }
[data-testid="stSidebar"] div[role="radiogroup"] label {
 padding:11px; margin:7px 0; border:1px solid #D6B77A;
 border-radius:11px; background:#87452F; min-height:44px;
}
[data-testid="stMainBlockContainer"] {
 width:100%!important; max-width:1100px; margin-inline:auto!important;
 padding:2.5rem clamp(1rem,3vw,2rem) 4rem!important;
}
[data-testid="stAppViewContainer"], [data-testid="stMain"], section.main {
 min-width:0!important; width:100%!important;
}
h1,h2,h3,h4,p,li,label { color:var(--cafe); }
.hero { background:var(--cafe); color:#FFF8E9; border-radius:22px;
 padding:clamp(24px,5vw,52px); margin-bottom:24px; }
.hero h1,.hero p,.hero span { color:#FFF8E9!important; }
.hero h1 { font-size:clamp(2rem,5vw,3.5rem); line-height:1.08; }
.eyebrow { color:#65301F; font-size:.88rem; font-weight:800; letter-spacing:.12em; text-transform:uppercase; }
.museum-card,.module-card,.character,.right-card,.notice {
 background:var(--papel); border:1px solid var(--borde); border-radius:16px; padding:18px; margin:12px 0; }
.right-card { border-left:7px solid var(--terracota); padding:20px 22px; }
.right-card h3 { color:#65301F; }
.notice { background:#E9DDC5; }
.fiction-label { display:inline-block; background:#F1D9A7; color:#38271F; border:1px solid #8B6B35;
 border-radius:8px; padding:8px 12px; font-weight:800; }
a { color:#71351F!important; }
button,[data-testid="stLinkButton"] a { min-height:44px; }
a:focus,button:focus,input:focus { outline:3px solid #1F5D78!important; outline-offset:3px!important; }
@media(max-width:800px) {
 [data-testid="stSidebar"] { width:min(86vw,19rem)!important; min-width:min(86vw,19rem)!important;
   max-width:min(86vw,19rem)!important; height:100dvh!important; }
 [data-testid="stSidebarCollapsedControl"] { top:.5rem!important; right:.65rem!important; }
 [data-testid="stMainBlockContainer"] { padding:3.5rem 1rem 2.5rem!important; }
 .hero { border-radius:14px; }
}
@media(min-width:801px) {
 [data-testid="stSidebar"] { width:19rem!important; min-width:19rem!important;
   max-width:19rem!important; height:100dvh!important; }
}
</style>
""", unsafe_allow_html=True)


def encabezado(etiqueta, titulo, descripcion=""):
    st.markdown(f'<div class="eyebrow">{html.escape(etiqueta)}</div>', unsafe_allow_html=True)
    st.title(titulo)
    if descripcion:
        st.write(descripcion)


def tarjeta(titulo, texto, icono="✦"):
    st.markdown(
        f'<div class="museum-card"><h3>{icono} {html.escape(titulo)}</h3><p>{html.escape(texto)}</p></div>',
        unsafe_allow_html=True,
    )


def video_y_documento(video):
    st.markdown(f'<div class="module-card"><h3>{html.escape(video["titulo"])}</h3></div>', unsafe_allow_html=True)
    embed_url = f'https://www.youtube-nocookie.com/embed/{video["youtube_id"]}'
    components.iframe(embed_url, height=315, scrolling=False)
    pdf_url = REPO_RAW + video["pdf"]
    st.markdown(
        f'<div class="notice"><strong>Documento de apoyo: {html.escape(video["tema_pdf"])}</strong><br>'
        'Lee o consulta el PDF relacionado con esta sala.</div>',
        unsafe_allow_html=True,
    )
    st.link_button(f'📄 Abrir {video["pdf"]}', pdf_url, use_container_width=True)
    with st.expander("Ver el documento aquí"):
        components.iframe(pdf_url, height=620, scrolling=True)


def hotspot_explorador():
    """Ilustración SVG con siete botones accesibles y panel de contenido dentro del mismo componente."""
    datos = []
    for i, derecho in enumerate(DERECHOS):
        video = VIDEOS[i]
        datos.append({
            "titulo": derecho["titulo"],
            "icono": derecho["icono"],
            "resumen": derecho["resumen"],
            "youtube": f'https://www.youtube.com/watch?v={video["youtube_id"]}',
            "pdf": REPO_RAW + video["pdf"],
        })

    # Los textos se escapan antes de insertarlos en el documento HTML.
    js_data = __import__("json").dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    components.html(f"""
    <div id="derechos-hotspots" class="hs-wrap">
      <style>
        .hs-wrap {{ font-family:Arial,sans-serif; color:#38271F; }}
        .hs-layout {{ display:grid; grid-template-columns:minmax(230px, .9fr) minmax(260px,1.1fr);
          gap:18px; align-items:center; }}
        .hs-art {{ position:relative; min-height:410px; border-radius:20px; overflow:hidden;
          background:linear-gradient(145deg,#E9DDC5,#F8F1E3); border:1px solid #C9B99B; }}
        .hs-art svg {{ width:100%; height:410px; display:block; }}
        .hs-point {{ position:absolute; transform:translate(-50%,-50%); width:44px;height:44px;
          border-radius:50%; border:3px solid #FFF9ED; background:#87452F;color:white;
          font-weight:800;font-size:16px;cursor:pointer;box-shadow:0 2px 8px #38271f55; }}
        .hs-point:hover,.hs-point:focus,.hs-point[aria-pressed="true"] {{ background:#38271F; outline:3px solid #D6B77A; }}
        .hs-panel {{ background:#FFF9ED;border:1px solid #C9B99B;border-left:7px solid #87452F;
          border-radius:18px;padding:22px;min-height:250px; }}
        .hs-panel h3 {{ margin-top:0;color:#65301F;font-size:1.35rem; }}
        .hs-panel p {{ line-height:1.6; }}
        .hs-links {{ display:flex;flex-wrap:wrap;gap:10px;margin-top:18px; }}
        .hs-links a {{ display:inline-block;background:#65301F;color:#FFF9ED!important;text-decoration:none;
          padding:12px 15px;border-radius:9px;font-weight:700; }}
        .hs-help {{ font-size:.92rem;color:#514337;margin:12px 4px 0; }}
        @media(max-width:650px) {{ .hs-layout {{grid-template-columns:1fr;}} .hs-art {{min-height:360px;}}
          .hs-art svg {{height:360px;}} .hs-panel {{min-height:0;}} }}
      </style>
      <div class="hs-layout">
        <div>
          <div class="hs-art" aria-label="Ilustración de una persona rodeada de siete puntos interactivos">
            <svg viewBox="0 0 360 410" role="img" aria-label="Figura humana simbólica">
              <circle cx="180" cy="75" r="43" fill="#D6B77A" stroke="#65301F" stroke-width="4"/>
              <path d="M125 145 Q180 112 235 145 L265 305 Q180 340 95 305 Z" fill="#87452F" stroke="#65301F" stroke-width="5"/>
              <path d="M130 155 L65 265 M230 155 L295 265" stroke="#65301F" stroke-width="22" stroke-linecap="round"/>
              <path d="M145 305 L130 385 M215 305 L230 385" stroke="#65301F" stroke-width="25" stroke-linecap="round"/>
              <path d="M148 68 Q180 42 212 68" fill="none" stroke="#65301F" stroke-width="4" stroke-linecap="round"/>
              <circle cx="165" cy="82" r="4" fill="#38271F"/><circle cx="195" cy="82" r="4" fill="#38271F"/>
              <path d="M166 101 Q180 111 194 101" fill="none" stroke="#38271F" stroke-width="3" stroke-linecap="round"/>
              <path d="M180 150 L180 290" stroke="#F1D9A7" stroke-width="5" stroke-linecap="round"/>
              <path d="M145 205 Q180 225 215 205" fill="none" stroke="#F1D9A7" stroke-width="4"/>
            </svg>
            <button class="hs-point" style="left:50%;top:13%" data-i="0" aria-label="Punto 1: Derecho a tener derechos" aria-pressed="true">1</button>
            <button class="hs-point" style="left:17%;top:38%" data-i="1" aria-label="Punto 2: Educación" aria-pressed="false">2</button>
            <button class="hs-point" style="left:83%;top:38%" data-i="2" aria-label="Punto 3: Información" aria-pressed="false">3</button>
            <button class="hs-point" style="left:13%;top:70%" data-i="3" aria-label="Punto 4: Participación política" aria-pressed="false">4</button>
            <button class="hs-point" style="left:87%;top:70%" data-i="4" aria-label="Punto 5: Acceso a la justicia" aria-pressed="false">5</button>
            <button class="hs-point" style="left:34%;top:91%" data-i="5" aria-label="Punto 6: Trabajo" aria-pressed="false">6</button>
            <button class="hs-point" style="left:66%;top:91%" data-i="6" aria-label="Punto 7: Dignidad" aria-pressed="false">7</button>
          </div>
          <p class="hs-help">Selecciona cualquiera de los siete puntos para explorar un derecho.</p>
        </div>
        <section class="hs-panel" aria-live="polite" aria-atomic="true">
          <div style="font-size:.85rem;font-weight:800;letter-spacing:.1em;color:#87452F">EXPLORA LOS DERECHOS</div>
          <h3 id="hs-title">⚖️ Derecho a tener derechos</h3>
          <p id="hs-text">Todas las personas tienen derechos y deben poder ejercerlos sin discriminación.</p>
          <div class="hs-links">
            <a id="hs-video" href="https://www.youtube.com/watch?v=rMizWVmnEZA" target="_blank" rel="noopener noreferrer">▶ Ver video</a>
            <a id="hs-pdf" href="{REPO_RAW}Derecho-FINAL.pdf" target="_blank" rel="noopener noreferrer">📄 Consultar PDF</a>
          </div>
        </section>
      </div>
      <script>
        const derechos = {js_data};
        const root = document.getElementById("derechos-hotspots");
        root.querySelectorAll(".hs-point").forEach(btn => {{
          btn.addEventListener("click", () => {{
            const d = derechos[Number(btn.dataset.i)];
            root.querySelectorAll(".hs-point").forEach(p => p.setAttribute("aria-pressed", "false"));
            btn.setAttribute("aria-pressed", "true");
            root.querySelector("#hs-title").textContent = d.icono + " " + d.titulo;
            root.querySelector("#hs-text").textContent = d.resumen;
            root.querySelector("#hs-video").href = d.youtube;
            root.querySelector("#hs-pdf").href = d.pdf;
          }});
        }});
      </script>
    </div>
    """, height=490, scrolling=False)


def ir_a_sala(destino):
    st.session_state["pagina"] = destino


with st.sidebar:
    st.markdown("## 🏛️ Conoce tus Derechos")
    st.caption("MUSEO EDUCATIVO DIGITAL")
    st.markdown("### Menú de salas")
    pagina = st.radio("Explora las salas", PAGINAS, key="pagina", label_visibility="collapsed")
    st.divider()
    st.caption("Selecciona una sala para visitarla. Puedes cambiar de sección cuando quieras.")
    st.caption("🔒 No se solicitan datos personales ni se guardan respuestas.")


if pagina == "Vestíbulo":
    st.markdown("""
    <section class="hero">
      <div class="eyebrow" style="color:#F1D9A7">MUSEO EDUCATIVO DIGITAL</div>
      <h1>Conoce tus Derechos</h1>
      <p>Un espacio para aprender, explorar y conversar sobre los derechos de las personas de género no conforme en Puerto Rico.</p>
      <p><strong>La dignidad y los derechos no son piezas del pasado: son parte de nuestra vida presente.</strong></p>
    </section>
    """, unsafe_allow_html=True)
    st.subheader("Bienvenida al recorrido")
    st.write("Este museo reúne materiales audiovisuales, documentos y preguntas para apoyar el aprendizaje. No necesitas crear una cuenta ni completar las salas en un orden obligatorio.")
    st.subheader("Explora los derechos")
    st.write("Pulsa los puntos numerados de la ilustración. Cada uno presenta una explicación y acceso al video y documento relacionado.")
    hotspot_explorador()
    c1, c2 = st.columns(2)
    with c1:
        tarjeta("Aprende", "Explora los temas y consulta los documentos de apoyo.", "📚")
        tarjeta("Reflexiona", "Lee un diálogo de ejemplo y considera distintas preguntas.", "💭")
    with c2:
        tarjeta("Consulta", "Encuentra los documentos disponibles en la biblioteca.", "📄")
        tarjeta("Cuida tu privacidad", "No hay registro, perfiles ni envío de comentarios.", "🔒")

elif pagina == "Mapa del museo":
    encabezado("Orientación", "Mapa del museo", "Selecciona una carta para entrar directamente a esa sala.")
    salas = [
        ("🚪 Vestíbulo", "Conoce el propósito del proyecto y explora los hotspots.", "Vestíbulo"),
        ("⚖️ Sala de derechos", "Explora cada tema en una carta con explicación y ejemplos.", "Sala de derechos"),
        ("🎬 Galería audiovisual", "Mira los siete videos y consulta cada PDF debajo.", "Galería audiovisual"),
        ("💭 Sala de reflexión", "Lee el diálogo de personajes ficticios y las preguntas guía.", "Sala de reflexión"),
        ("📚 Biblioteca", "Accede directamente a los siete documentos PDF.", "Biblioteca"),
        ("ℹ️ Información del proyecto", "Consulta privacidad, accesibilidad y alcance educativo.", "Información del proyecto"),
    ]
    cols = st.columns(2)
    for i, (titulo, descripcion, destino) in enumerate(salas):
        with cols[i % 2]:
            st.markdown('<div class="museum-card">', unsafe_allow_html=True)
            st.markdown(f"### {titulo}\n{descripcion}")
            st.button("Entrar →", key=f"mapa_{i}", use_container_width=True,
                      on_click=ir_a_sala, args=(destino,))
            st.markdown("</div>", unsafe_allow_html=True)

elif pagina == "Sala de derechos":
    encabezado("Galería temática", "Derechos y protecciones",
               "Cada carta explica un tema, cómo puede manifestarse en la vida diaria y qué preguntas ayudan a reconocer posibles barreras.")
    st.markdown('<div class="notice"><strong>Importante:</strong> estas cartas ofrecen orientación educativa general. No sustituyen asesoría legal. Para decisiones concretas, verifica la legislación y las decisiones judiciales vigentes en fuentes oficiales.</div>', unsafe_allow_html=True)
    if "derecho_seleccionado" not in st.session_state:
        st.session_state["derecho_seleccionado"] = 0
    cols = st.columns(3)
    for i, d in enumerate(DERECHOS):
        with cols[i % 3]:
            st.button(f'{d["icono"]} {i+1:02d} · {d["titulo"]}',
                      key=f"derecho_{i}", use_container_width=True,
                      type="primary" if st.session_state["derecho_seleccionado"] == i else "secondary",
                      on_click=lambda n=i: st.session_state.update({"derecho_seleccionado": n}))
    seleccionado = DERECHOS[st.session_state["derecho_seleccionado"]]
    st.markdown(f"""
    <article class="right-card">
      <h3>{seleccionado["icono"]} {html.escape(seleccionado["titulo"])}</h3>
      <h4>¿Qué significa?</h4><p>{html.escape(seleccionado["que"])}</p>
      <h4>Ejemplos en la vida diaria</h4><p>{html.escape(seleccionado["ejemplos"])}</p>
      <h4>¿Qué podría ser una barrera?</h4><p>{html.escape(seleccionado["barrera"])}</p>
      <h4>¿Cómo orientarte?</h4><p>{html.escape(seleccionado["pasos"])}</p>
    </article>
    """, unsafe_allow_html=True)
    idx = DERECHOS.index(seleccionado)
    v = VIDEOS[idx]
    a, b = st.columns(2)
    with a:
        st.link_button("▶ Ver video relacionado", f'https://www.youtube.com/watch?v={v["youtube_id"]}', use_container_width=True)
    with b:
        st.link_button("📄 Consultar PDF", REPO_RAW + v["pdf"], use_container_width=True)
    st.caption("Las explicaciones son educativas y generales; no constituyen una determinación legal sobre un caso particular.")

elif pagina == "Galería audiovisual":
    encabezado("Exhibición principal", "Galería audiovisual", "Mira cada video y encontrarás el documento de apoyo justo debajo.")
    st.markdown('<div class="notice">Los documentos se enlazan por el tema indicado en el nombre de cada PDF; su contenido interno debe revisarse para confirmar el pareo temático.</div>', unsafe_allow_html=True)
    for video in VIDEOS:
        video_y_documento(video)
        st.divider()

elif pagina == "Sala de reflexión":
    encabezado("Diálogo guiado", "Sala de reflexión", "Una conversación de muestra para abrir preguntas y pensar colectivamente.")
    st.markdown('<div class="fiction-label">⚠ PERSONAJES Y MENSAJES COMPLETAMENTE FICTICIOS</div><div class="notice">Este diálogo fue escrito para ilustrar una conversación respetuosa. No representa publicaciones de visitantes, testimonios ni experiencias reales.</div>', unsafe_allow_html=True)
    for p in PERSONAJES:
        st.markdown(f'<div class="character"><strong>{html.escape(p["nombre"])}</strong><br><small>Personaje ficticio · Pronombres: {html.escape(p["pronombres"])}</small><p>{html.escape(p["texto"])}</p></div>', unsafe_allow_html=True)
    st.subheader("Preguntas para reflexionar")
    preguntas = [
        "¿Qué significa que una institución trate a cada persona con dignidad?",
        "¿Cómo podemos compartir información sobre derechos sin difundir datos incorrectos?",
        "¿Qué diferencia hay entre escuchar para apoyar y asumir lo que otra persona necesita?",
        "¿Dónde podríamos buscar orientación confiable ante una situación de discrimen?",
    ]
    for i, pregunta in enumerate(preguntas, 1):
        st.markdown(f"**{i}.** {pregunta}")
    st.caption("No hay caja de comentarios ni botón de publicar. Tus reflexiones no se envían ni se almacenan en esta aplicación.")

elif pagina == "Biblioteca":
    encabezado("Archivo documental", "Biblioteca", "Los siete PDF disponibles en el repositorio del proyecto.")
    for v in VIDEOS:
        st.markdown(f'**{v["tema_pdf"]}**')
        st.link_button(f'📄 Abrir {v["pdf"]}', REPO_RAW + v["pdf"], use_container_width=True)
    st.caption("Los documentos se alojan en GitHub. La disponibilidad depende del acceso a internet y del servicio externo.")

elif pagina == "Información del proyecto":
    encabezado("Transparencia", "Información del proyecto")
    st.subheader("Propósito")
    st.write("Recurso educativo sobre derechos de las personas de género no conforme en Puerto Rico. Su contenido busca facilitar el aprendizaje y la reflexión.")
    st.subheader("Privacidad")
    st.markdown("""
    - No se solicita nombre, correo, cuenta ni ubicación.
    - No hay formularios para publicar ni enviar respuestas.
    - No se guardan perfiles, comentarios, progreso ni historial dentro de la app.
    - La aplicación no incorpora analítica de comportamiento propia.
    - Los videos se cargan desde YouTube y los PDF desde GitHub. Esos servicios externos pueden procesar información técnica de conexión.
    """)
    st.subheader("Accesibilidad")
    st.markdown("""
    - Diseño adaptable a pantallas pequeñas y grandes.
    - Los hotspots son botones con nombres accesibles y pueden enfocarse con teclado.
    - Los videos dependen de las funciones de subtítulos disponibles en YouTube.
    - Los PDF pueden tener barreras de accesibilidad si sus documentos originales no están etiquetados o no incluyen texto seleccionable.
    """)
    st.subheader("Alcance")
    st.warning("Este recurso es educativo y no constituye asesoría legal. Verifica las leyes, reglamentos y decisiones judiciales en sus fuentes oficiales.")
    st.caption("Proyecto educativo · Puerto Rico")
