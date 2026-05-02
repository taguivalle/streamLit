import pandas as pd
import numpy as np
import streamlit as st
import time
import re
import requests
from pathlib import Path
from streamlit_lottie import st_lottie  # type: ignore

# Configuración de la página de Streamlit
st.set_page_config(
    page_title="Introducción a Demo Streamlit - Grupo Atrium",
    page_icon="🏠",
    layout="centered"
)


# ============================================
# CARGAR ESTILOS CSS EXTERNOS
# ============================================
def cargar_css(ruta_archivo):
    """Lee un archivo CSS y lo inyecta en Streamlit.
    Si el archivo no existe, lo crea automáticamente."""
    # Obtener la carpeta donde está app.py (raíz del proyecto)
    carpeta_raiz = Path(__file__).parent
    ruta_absoluta = carpeta_raiz / ruta_archivo

    # Contenido por defecto para cada archivo CSS
    contenidos_css = {
        "global.css": """
/* ==========================================
   RESET GLOBAL - FORZAR MODO CLARO
   ========================================== */

/* 1. Forzar fondo blanco en toda la app */
.stApp, body, html {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
}

/* 2. Forzar blanco en contenedores principales */
.block-container, .main, .sidebar, .stApp {
    background-color: #ffffff !important;
}

/* 3. Forzar blanco en TODOS los inputs y contenedores de componentes */
[data-testid="stFileUploader"], 
[data-testid="stPopover"], 
[data-testid="stExpander"], 
[data-testid="stDialog"],
.stFileUploader, .stPopover, .stExpander, .stDialog,
.stFileUploader *, .stPopover *, .stExpander *, .stDialog * {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
    border-color: #ced4da !important;
}

/* 4. Específico para el área de subida de archivos */
.stFileUploader {
    background-color: #ffffff !important;
    border: 2px dashed #ced4da !important;
}
.stFileUploader > div {
    background-color: #ffffff !important;
}
.stFileUploader label {
    color: #2c3e50 !important;
}

/* 5. Específico para Popovers y Menús */
.stPopover, .stPopover > div {
    background-color: #ffffff !important;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1) !important;
}

/* 6. Asegurar que los textos sean oscuros */
h1, h2, h3, h4, h5, h6, p, span, label, div, li, a {
    color: #2c3e50 !important;
}

/* 7. Asegurar que los inputs tengan fondo blanco */
input, textarea, select {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
}

/* 8. Lottie Container */
.lottie-container {
    background-color: #ffffff !important;
}
""",
    }

    # Si el archivo existe, cargarlo
    if ruta_absoluta.exists():
        with open(ruta_absoluta, encoding="utf-8") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    else:
        # Si NO existe, crear la carpeta y el archivo automáticamente
        ruta_absoluta.parent.mkdir(parents=True, exist_ok=True)
        nombre_archivo = Path(ruta_archivo).name
        contenido = contenidos_css.get(nombre_archivo, "/* CSS vacío */")

        with open(ruta_absoluta, "w", encoding="utf-8") as f:
            f.write(contenido)

        # Cargar el contenido recién creado
        st.markdown(f"<style>{contenido}</style>", unsafe_allow_html=True)


# Cargar todos los archivos CSS
# (Si no existen, se crearán automáticamente)
cargar_css("css/global.css")
cargar_css("css/button.css")
cargar_css("css/forms.css")
cargar_css("css/utils.css")

# ============================================
# ENCABEZADO DE LA APLICACIÓN
# ============================================
col1, col2 = st.columns([1, 4])

with col1:
    ruta_icono = Path(__file__).parent.parent / "assets" / \
        "icons" / "organization.ico"
    if ruta_icono.exists():
        st.image(str(ruta_icono), width=50)
    else:
        st.write("🏢")  # Emoji de respaldo si no encuentra el ícono
with col2:
    st.title("Framework Proyecto Streamlit + MongoDB")

st.write("En este panel veremos los componentes básicos de Streamlit como utilidades aisladas")

st.write("---")  # Espacio Línea divisoria con texto

# ============================================================
# SECCIÓN 1: Formulario con validaciones
# ============================================================

# --- Diccionario de indicativos de país ---
indicativos_pais = {
    "🇨🇴 Colombia (+57)": "+57",
    "🇲🇽 México (+52)": "+52",
    "🇦🇷 Argentina (+54)": "+54",
    "🇪🇸 España (+34)": "+34",
    "🇺🇸 Estados Unidos (+1)": "+1",
    "🇧🇷 Brasil (+55)": "+55",
    "🇨🇱 Chile (+56)": "+56",
    "🇪🇨 Ecuador (+593)": "+593",
    "🇵🇪 Perú (+51)": "+51",
    "🇻🇪 Venezuela (+58)": "+58",
    "🇵🇦 Panamá (+507)": "+507",
    "🇬🇹 Guatemala (+502)": "+502",
    "🇨🇺 Cuba (+53)": "+53",
    "🇩🇴 Rep. Dominicana (+1-809)": "+1809",
    "🇭🇳 Honduras (+504)": "+504",
}

# --- Introducir Nombres ---
nombre_usuario = st.text_input(
    "¿Cuáles son tus nombres?",
    max_chars=50,
    placeholder="Ej: Juan Carlos"
)

# Validación inteligente del nombre
error_nombre = False
if nombre_usuario:
    nombre_limpio = nombre_usuario.strip()
    if len(nombre_limpio) < 2:
        st.error("⚠️ El nombre debe tener al menos 2 caracteres.")
        error_nombre = True
    elif not nombre_limpio.replace(" ", "").isalpha():
        st.error("⚠️ El nombre solo debe contener letras y espacios.")
        error_nombre = True
    elif nombre_limpio.count(" ") > 3:
        st.warning("⚠️ Parece que tienes muchos espacios. ¿Es correcto?")
    elif nombre_limpio.lower() in ["juan juan", "pedro pedro", "maria maria"]:
        st.warning(
            "⚠️ ¿El nombre se repite? Verifica si es un error de escritura.")

# --- Introducir Apellidos ---
apellido_usuario = st.text_input(
    "¿Cuáles son tus apellidos?",
    max_chars=50,
    placeholder="Ej: Pérez García"
)

# Validación inteligente del apellido
error_apellido = False
if apellido_usuario:
    apellido_limpio = apellido_usuario.strip()
    if len(apellido_limpio) < 2:
        st.error("⚠️ El apellido debe tener al menos 2 caracteres.")
        error_apellido = True
    elif not apellido_limpio.replace(" ", "").isalpha():
        st.error("⚠️ El apellido solo debe contener letras y espacios.")
        error_apellido = True

# --- Teléfono con indicativo ---
st.subheader("📞 Teléfono")

col_indicativo, col_numero = st.columns([2, 3])

with col_indicativo:
    pais_seleccionado = st.selectbox(
        "Indicativo del país",
        options=list(indicativos_pais.keys()),
        index=0
    )

with col_numero:
    telefono = st.text_input(
        "Número de teléfono",
        max_chars=15,
        placeholder="Ej: 3001234567"
    )

# Validación inteligente del teléfono
error_telefono = False
indicativo = indicativos_pais[pais_seleccionado]
if telefono:
    if not telefono.isdigit():
        st.error(
            "⚠️ El teléfono solo debe contener números (sin espacios ni guiones).")
        error_telefono = True
    elif len(telefono) < 7:
        st.error("⚠️ El número parece muy corto (mínimo 7 dígitos).")
        error_telefono = True
    elif len(telefono) > 12:
        st.error("⚠️ El número parece muy largo (máximo 12 dígitos).")
        error_telefono = True
    elif telefono.startswith("000") or telefono.startswith("111"):
        st.warning("⚠️ ¿El número comienza con ceros o unos repetidos? Verifica.")

# --- Introducir Edad ---
st.subheader("🎂 Edad")

edad = st.number_input(
    "¿Cuántos años tienes?",
    min_value=8,
    max_value=120,
    value=18,
    step=1,
    help="La edad permitida es entre 8 y 120 años."
)

# Validación inteligente de la edad
error_edad = False
if edad < 12:
    st.info("🧒 Eres un niño/a — ¡bienvenido al mundo de la programación!")
elif edad < 18:
    st.info("🧑 Eres adolescente — ¡gran momento para aprender Python!")
elif edad < 60:
    st.info("🧑‍💻 Eres adulto — ¡a construir proyectos increíbles!")
else:
    st.info("🧓 Eres adulto mayor — ¡nunca es tarde para programar!")

# Alerta si la edad es inusualmente alta (aunque esté dentro del rango)
if edad > 100:
    st.warning("⚠️ ¡Wow! Una edad muy avanzada. ¿Estás seguro de que es correcta?")

# --- Correo electrónico ---
st.subheader("📧 Correo electrónico")

correo = st.text_input(
    "Ingresa tu correo electrónico",
    max_chars=60,
    placeholder="Ej: tatan25@gmail.com"
)

# Función para validar formato de correo


def validar_correo(email):
    patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(patron, email) is not None


# Validación inteligente del correo
error_correo = False
if correo:
    if not validar_correo(correo):
        st.error("⚠️ Formato de correo inválido. Ejemplo válido: tatan25@gmail.com")
        error_correo = True
    elif "gmail.com" not in correo and "hotmail.com" not in correo and "outlook.com" not in correo:
        st.info("ℹ️ Nota: Usas un dominio poco común. Asegúrate de que sea correcto.")
    elif correo.count("@") > 1:
        st.error("⚠️ El correo no puede tener más de un símbolo '@'.")
        error_correo = True
    else:
        st.success(f"✅ Correo válido: {correo}")

# --- Botón de envío con imagen ---
# --- Botón de envío con imagen ---
st.divider()
st.write("")

col1, col2 = st.columns([1, 3])
with col1:
    ruta_persona = Path(__file__).parent.parent / \
        "assets" / "img" / "person.png"
    if ruta_persona.exists():
        st.image(str(ruta_persona), width=50)
    else:
        st.write("👤")  # Emoji de respaldo

with col2:
    # Deshabilitar el botón si hay errores críticos
    boton_deshabilitado = error_nombre or error_apellido or error_telefono or error_correo

    if st.button("📩 Registrar datos", type="primary", disabled=boton_deshabilitado):
        # Validación final (por seguridad)
        errores_finales = []

        if not nombre_usuario or len(nombre_usuario.strip()) < 2:
            errores_finales.append("Nombre incompleto")
        if nombre_usuario and not nombre_usuario.strip().replace(" ", "").isalpha():
            errores_finales.append("El nombre solo debe contener letras")

        if not apellido_usuario or len(apellido_usuario.strip()) < 2:
            errores_finales.append("Apellido incompleto")
        if apellido_usuario and not apellido_usuario.strip().replace(" ", "").isalpha():
            errores_finales.append("El apellido solo debe contener letras")

        if not telefono:
            errores_finales.append("Teléfono requerido")
        elif not telefono.isdigit() or len(telefono) < 7:
            errores_finales.append("Teléfono inválido")

        if correo and not validar_correo(correo):
            errores_finales.append("Correo con formato inválido")
        elif not correo:
            errores_finales.append("Correo requerido")

        if errores_finales:
            st.error("❌ Corrige los siguientes errores antes de continuar:")
            for error in errores_finales:
                st.write(f"  • {error}")
        else:
            st.success(
                f"✅ {nombre_usuario.strip() if nombre_usuario else 'Usuario'} — ¡Registro exitoso!")
            st.write(f"**Nombre:** {nombre_usuario.strip()}")
            st.write(f"**Apellido:** {apellido_usuario.strip()}")
            st.write(f"**Teléfono:** {indicativo} {telefono}")
            st.write(f"**Edad:** {edad} años")
            st.write(f"**Correo:** {correo}")
            st.balloons()

st.write("---")  # Línea divisoria

# ============================================================
# SECCIÓN 2: Botón simple
# ============================================================
st.header("2. Un botón Interactivo con Efectos ✨")

st.write(f"👆 {nombre_usuario.strip() if nombre_usuario else 'Usuario'} — Pasa el cursor sobre el botón para ver los efectos hover: ")

# Botón con icono y estilo mejorado
col_btn, col_info = st.columns([3, 1])

with col_btn:
    if st.button("🎯 Haz click aquí", type="secondary"):
        st.success("✅ ¡Has pulsado el botón!")
        st.balloons()
    else:
        st.info(
            f"👆 {nombre_usuario.strip() if nombre_usuario else 'Usuario'} — Esperando a que pulses...")

with col_info:
    st.caption(
        "💡 Tip: Los efectos hover son como los de los checkboxes y expanders")

st.write("---")  # Línea divisoria

# ============================================================
# SECCIÓN 3: Checkbox
# ============================================================

st.header("3. Checkbox")

activado = st.checkbox("Mostrar el mensaje oculto")
if activado:
    st.info(
        f"{nombre_usuario.strip()} Este mensaje aparecerá si el Checkbox es activado...")

# ============================================================
# SECCIÓN 4: Selectbox
# ============================================================
st.write("---")  # Línea divisoria

st.header("4. Selectbox")

opcion = st.selectbox(
    "¿Cuál es tu lenguaje favorito?",
    ("Python", "JavaScript", "C++", "Java")
)

st.write(f"Excelente, {nombre_usuario} has seleccionado: {opcion}")

# ============================================================
# SECCIÓN 5: ingresar tabs y expanders
# ============================================================
st.write("---")  # Línea divisoria
st.header("5. Tabs y Expanders")
tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2", "Tab 3"])
with tab1:
    st.write("Contenido de la Tab 1")
with tab2:
    df = pd.DataFrame({
        "Columna Indice": ["Fila 1", "Fila 2", "Fila 3"],
        "Columna A": [1, 2, 3],
        "Columna B": ["X", "Y", "Z"]
    }).set_index("Columna Indice")
    st.table(df)

with tab3:
    st.write("Contenido de la Tab 3")
with st.expander(f"{nombre_usuario.strip()} Haz click para expandir"):
    st.write(f"{nombre_usuario.strip()} ¡Has expandido el contenido oculto!")

# ============================================================
# SECCIÓN 6: sidebar
# ============================================================
st.write("---")  # Línea divisoria
st.header("6. Sidebar")
st.sidebar.title("Panel Lateral")
st.sidebar.radio("Selecciona una opción", ["Opción 1", "Opción 2", "Opción 3"])

# ============================================================
# SECCIÓN 7: slider y date
# ============================================================
st.write("---")  # Línea divisoria
st.header("7. Slider y Date")
nivel = st.slider("Selecciona el nivel de dificultad", 0, 100, 50)
fecha = st.date_input("Selecciona una fecha importante")
st.write(f"Nivel seleccionado: {nivel}")
st.write(f"Fecha seleccionada: {fecha}")

# ============================================================
# SECCIÓN 8: gráficos con matplotlib y seaborn
# ============================================================
st.write("---")  # Línea divisoria
st.header("8. Gráficos")
col1, col2 = st.columns(2)
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["Serie A", "Serie B", "Serie C"]
)
with col1:
    st.line_chart(chart_data)
with col2:
    st.area_chart(chart_data)

# ============================================================
# SECCIÓN 9: utilizar los mapas de Streamlit
# ============================================================
st.write("---")  # Línea divisoria

st.header("9. Mapas")
map_data = pd.DataFrame(
    np.random.randn(100, 2) / [50, 50] + [37.76, -122.4],
    columns=["lat", "lon"]
)
st.map(map_data)

# ============================================================
# SECCIÓN 10: Multimedia (imágenes, audio, video)
# ============================================================
st.write("---")
st.header("10. Multimedia 🎬")

col1, col2, col3 = st.columns(3)

with col1:
    # ✅ OPCIÓN A: Usar URL pública (recomendado para probar)
    st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png",
             caption="Logo Streamlit", use_column_width=None)

    # OPCIÓN B: Si se tienes imagen local, usa esta:
    # ruta_imagen = Path(__file__).parent / "assets" / "img" / "streamlit.png"
    # if ruta_imagen.exists():
    #     st.image(str(ruta_imagen), caption="Imagen de ejemplo", use_column_width=True)
    # else:
    #     st.write("🖼️")

with col2:
    st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
    st.caption("🎵 Audio externo (haz clic para reproducir)")

with col3:
    # ✅ CORREGIDO: URL embed correcta
    youtube_id = "1q3T93ZjDNw"
    st.video(f"https://www.youtube.com/embed/{youtube_id}")
    st.caption("🎥 Video de YouTube (embed)")

# ============================================================
# SECCIÓN 11:fedback y animaciones Lottie
# ============================================================
st.write("---")
st.header("11. Feedback")
if st.button("Mostrar error"):
    st.error("¡Ha ocurrido un error inesperado!")
if st.button("Mostrar advertencia"):
    st.warning("⚠️ Ten cuidado con esta acción.")
if st.button("Mostrar información"):
    st.info("ℹ️ Esta es una información importante.")
if st.button("Mostrar feedback"):
    with st.spinner("Procesando..."):
        time.sleep(2)
    st.success("¡Proceso completado!")
st.exception(
    "¡Ups! Algo salió mal. Este es un ejemplo de excepción para mostrar el feedback de error.")


# ============================================================
# SECCIÓN 12: Snippets de progreso
# ============================================================
st.write("---")
st.header("12. Snippets de progreso")
if st.button("Iniciar proceso largo"):
    with st.spinner("Procesando..."):
        barra_progreso = st.progress(0)
        for i in range(100):
            time.sleep(0.05)
            barra_progreso.progress(i + 1)
    st.success("¡Proceso completado!")
    st.balloons()
    st.snow()

# ============================================================
# SECCIÓN 13: simular pipelines de carga
# ============================================================
st.write("---")
st.header("13. Simulación de Status")
if st.button("Iniciar pipeline de carga"):
    with st.status("Iniciando pipeline...", expanded=True) as estado:
        st.write("🔄 Paso 1: Cargando datos...")
        time.sleep(2)
        st.write("🔄 Paso 2: Procesando datos...")
        time.sleep(2)
        st.write("🔄 Paso 3: Guardando resultados...")
        time.sleep(2)
        st.success("✅ Pipeline completado con éxito!")

# ============================================================
# SECCIÓN 14: File Uploader
# ============================================================
st.write("---")
# 👇 INYECCIÓN DE CSS INLINE PARA FORZAR FONDO BLANCO
st.markdown("""
<style>
/* Forzar fondo blanco en File Uploader */
[data-testid="stFileUploader"] {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
}
[data-testid="stFileUploader"] * {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
}
</style>
""", unsafe_allow_html=True)

st.header("14. File Uploader 📁")
archivo_subido = st.file_uploader("Sube un archivo CSV", type=["csv", "json"])
if archivo_subido is not None:
    st.write(f"Archivo subido: {archivo_subido.name}")
    try:
        if archivo_subido.name.endswith(".csv"):
            df = pd.read_csv(archivo_subido)
        elif archivo_subido.name.endswith(".json"):
            df = pd.read_json(archivo_subido)
        st.write("Contenido del archivo:")
        st.dataframe(df)
    except Exception as e:
        st.error(f"Error al procesar el archivo: {e}")

# ============================================================
# SECCIÓN 15: elegir colores con color picker
# ============================================================
st.write("---")  # Línea divisoria
st.header("15. Color Picker")
color_elegido = st.color_picker("Elige tu color favorito", "#00ff00")
st.write(color_elegido)
# st.rerun()  # Para actualizar el color en tiempo real (opcional)

# ============================================================
# SECCIÓN 16: Métricas
# ============================================================
st.write("---")  # Línea divisoria
st.header("16. Métricas")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Ventas", "$10,000", "+5%")
with col2:
    st.metric("Usuarios", "1,200", "-2%")
with col3:
    st.metric("Satisfacción", "85%", "+3%")

# ============================================================
# SECCIÓN 17: Expander con código
# ============================================================
st.write("---")  # Línea divisoria
st.header("17. Expander con Código")
with st.expander("Ver código de ejemplo"):
    st.code("""def mi_funcion():
            print("¡Hola, Streamlit!")
    pass""", language="python")

# ============================================================
# SECCIÓN 18: Popovers
# ============================================================
st.write("---")
# 👇 INYECCIÓN DE CSS INLINE PARA FORZAR FONDO BLANCO
st.markdown("""
<style>
/* Forzar fondo blanco en Popovers */
[data-testid="stPopover"] {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
}
[data-testid="stPopover"] * {
    background-color: #ffffff !important;
    color: #2c3e50 !important;
}
</style>
""", unsafe_allow_html=True)

st.header("18. Popovers 💬")
st.write("Opciones rápidas")
with st.popover("Opciones rápidas"):
    dificultad = st.selectbox("Selecciona dificultad", [
                              "Fácil", "Medio", "Difícil"])
    st.write(f"Dificultad seleccionada: {dificultad}")
    if st.button("Guardar configuración"):
        st.success(f"¡Configuración guardada! Dificultad: {dificultad}")


# ============================================================
# SECCIÓN 19: Dialog Modal
# ============================================================
st.write("---")  # Línea divisoria
st.header("19. Dialog Modal")


@st.dialog("Confirmar acción")
def mostrar_dialogo():
    st.write("Esto es una ventana modal.")
    if st.button("Cerrar"):
        st.info("Modal cerrado.")


if st.button("Abrir Dialog Modal"):
    mostrar_dialogo()
if st.button("Abrir Dialog Modal con confirmación"):
    mostrar_dialogo()


# ============================================================
# SECCIÓN 20: Lottie Animations
# ============================================================
st.write("---")
st.header("20. Lottie Animations 🎬")


def cargar_lottie(url):
    try:
        respuesta = requests.get(url)
        if respuesta.status_code == 200:
            return respuesta.json()
        else:
            st.error(f"Error al cargar Lottie: HTTP {respuesta.status_code}")
            return None
    except Exception as e:
        st.error(f"Excepción al cargar Lottie: {e}")
        return None


# URL alternativa que funciona 100%
lottie_url = "https://assets5.lottiefiles.com/packages/lf20_w51pcehl.json"
lottie_animacion = cargar_lottie(lottie_url)
if lottie_animacion:
    st_lottie(lottie_animacion, height=300)
else:
    st.info("ℹ️ Animación Lottie no disponible. Usa una URL alternativa.")
