import streamlit as st
import google.generativeai as genai

# 1. CONFIGURACIÓN VISUAL (Para que la página sea acogedora)
st.set_page_config(
    page_title="Nexo | Consultoría de Bienestar", 
    page_icon="🌿", 
    layout="centered"
)

# Estilo personalizado: Color de fondo y botones
st.markdown("""
    <style>
    .stApp { background-color: #fcfdfc; }
    .stChatMessage { border-radius: 15px; margin-bottom: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("🌿 Centro de Apoyo Nexo")
st.markdown("### Un espacio seguro para hablar, desahogarte y encontrar claridad.")
st.caption("Acompañamiento inteligente para personas que se sienten solas o agobiadas.")

# 2. CONFIGURACIÓN DE LA IA (Claves ya integradas)
# Nota: Por seguridad, en el futuro puedes usar Secrets, pero aquí lo dejo directo como pediste.
API_KEY = "AIzaSyDB7YL7ZaNNa84FjqaxalhrFFPqc28Kgv4"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# 3. EL "CEREBRO" DEL CONSULTOR (Instrucciones maestras)
system_prompt = (
    "Actúa como un consultor experto en bienestar emocional, relaciones y soledad. "
    "Tu tono debe ser cálido, empático y profesional. "
    "REGLAS DE ORO: "
    "1. Valida las emociones del usuario (ej. 'Entiendo que te sientas así...'). "
    "2. No des consejos genéricos; haz preguntas para profundizar. "
    "3. Ayuda a analizar conflictos de pareja desde la comunicación asertiva. "
    "4. Si hay señales de crisis grave, sugiere contactar a un profesional de salud local. "
    "5. Mantén las respuestas breves y fáciles de leer."
)

# 4. GESTIÓN DEL HISTORIAL (Memoria de la conversación)
if "messages" not in st.session_state:
    st.session_state.messages = []
    # Mensaje de bienvenida automático
    welcome_msg = "Hola. Soy Nexo, tu consultor de bienestar. ¿Qué te hace sentir agobiado/a hoy o de qué te gustaría hablar?"
    st.session_state.messages.append({"role": "assistant", "content": welcome_msg})

# Mostrar los mensajes del historial
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. LÓGICA DE INTERACCIÓN
if prompt := st.chat_input("Escribe aquí lo que sientes..."):
    # Agregar mensaje del usuario al historial
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generar respuesta con la IA
    with st.chat_message("assistant"):
        with st.spinner("Escuchándote con atención..."):
            try:
                # Construimos el contexto para que la IA sepa de qué venimos hablando
                contexto = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages[-6:]])
                full_query = f"{system_prompt}\n\nHistorial:\n{contexto}\n\nUsuario: {prompt}"
                
                response = model.generate_content(full_query)
                texto_respuesta = response.text
                
                st.markdown(texto_respuesta)
                # Guardar respuesta de la IA
                st.session_state.messages.append({"role": "assistant", "content": texto_respuesta})
            except Exception as e:
                st.error("Lo siento, tuve un pequeño problema de conexión. ¿Podrías repetirme eso?")

# 6. BARRA LATERAL (Monetización y Recursos)
st.sidebar.header("Tu Espacio Nexo")
st.sidebar.info("Este chat es privado. Tus datos no se guardan permanentemente una vez cierres la pestaña.")
st.sidebar.markdown("---")
st.sidebar.subheader("¿Necesitas más ayuda?")
st.sidebar.write("⬇️ **Recursos Premium**")
if st.sidebar.button("Descargar Guía Anti-Agobio (PDF)"):
    st.sidebar.write("🔗 *Enlace de pago (Próximamente)*")
st.sidebar.write("👤 **Consultoría con Humano**")
if st.sidebar.button("Agendar sesión 1-a-1"):
    st.sidebar.write("🔗 *Agenda tu cita (Próximamente)*")
