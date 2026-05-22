import streamlit as st
import random
 
st.set_page_config(
    page_title="Zentra",
    page_icon="🌍",
    layout="centered"
)
 
st.markdown("""
# 🌍 Zentra
### Encuentra tu equilibrio 🧠✨
""")
 
st.markdown("---")
 
def clasificar_perfil(energia, estres, sociabilidad):
    if energia == "alta" and estres == "alto":
        if sociabilidad == "alta":
            return "fiestero_extremo"
        else:
            return "aventura_intensa"
    elif energia == "alta" and estres == "bajo":
        return "explorador_activo"
    elif energia == "media" and estres == "medio":
        return "equilibrado"
    elif energia == "baja" and estres == "alto":
        return "necesita_recuperar"
    elif energia == "baja" and estres == "bajo":
        return "tranquilo_reflexivo"
    elif sociabilidad == "alta":
        return "social"
    else:
        return "mixto"
 
def generar_actividades(perfil, dias):
    actividades = {
        "fiestero_extremo": [
            "Fiesta nocturna en discoteca",
            "Beach party",
            "Festival de música",
            "Ruta de bares",
            "Concierto en vivo",
            "Evento social multitudinario",
            "Karting competitivo"
        ],
        "aventura_intensa": [
            "Paracaidismo",
            "Senderismo extremo",
            "Surf",
            "Escalada",
            "Rafting",
            "Buceo",
            "Ruta en quad"
        ],
        "explorador_activo": [
            "Ruta en bici por la ciudad",
            "Senderismo moderado",
            "Tour urbano activo",
            "Kayak",
            "Excursión cultural dinámica",
            "Ruta gastronómica",
            "Visita a miradores"
        ],
        "equilibrado": [
            "Tour guiado",
            "Museo",
            "Restaurante típico",
            "Paseo por la ciudad",
            "Actividad cultural",
            "Mercado local",
            "Atardecer en un mirador"
        ],
        "necesita_recuperar": [
            "Spa",
            "Meditación",
            "Paseo por la naturaleza",
            "Lectura en la playa",
            "Yoga",
            "Masaje relajante",
            "Tarde tranquila en lago"
        ],
        "tranquilo_reflexivo": [
            "Café tranquilo",
            "Museo",
            "Paseo solitario",
            "Fotografía",
            "Lectura",
            "Jardín botánico",
            "Galería de arte"
        ],
        "social": [
            "Cena en grupo",
            "Evento cultural",
            "Actividad grupal",
            "Tour social",
            "Networking",
            "Festival urbano",
            "Clase grupal divertida"
        ],
        "mixto": [
            "Explorar ciudad",
            "Actividad ligera",
            "Visita cultural",
            "Descubrimiento local",
            "Paseo",
            "Mercado tradicional",
            "Excursión corta"
        ]
    }
    lista = actividades[perfil]
    if dias <= len(lista):
        return random.sample(lista, dias)
    else:
        return [random.choice(lista) for _ in range(dias)]
 
def ajustar_social(actividades, sociabilidad):
    resultado = []
    for act in actividades:
        if sociabilidad == "baja":
            resultado.append(act + " (plan individual)")
        elif sociabilidad == "media":
            resultado.append(act + " (grupo pequeño)")
        else:
            resultado.append(act + " (grupo grande / social)")
    return resultado
 
def generar_destino(perfil):
    destinos = {
        "fiestero_extremo": ["Ibiza", "Mykonos", "Las Vegas"],
        "aventura_intensa": ["Islandia", "Costa Rica", "Nepal"],
        "explorador_activo": ["Barcelona", "Lisboa", "Tokio"],
        "equilibrado": ["Roma", "París", "Madrid"],
        "necesita_recuperar": ["Bali", "Maldivas", "Tailandia"],
        "tranquilo_reflexivo": ["Kioto", "Praga", "Florencia"],
        "social": ["Nueva York", "Londres", "Berlín"],
        "mixto": ["Ámsterdam", "Viena", "Budapest"]
    }
    return random.choice(destinos[perfil])
 
def crear_tabla(plan):
    dias = []
    actividades = []
    for i in range(len(plan)):
        dias.append(f"Día {i+1}")
        actividades.append(plan[i])
    return {"Día": dias, "Actividad": actividades}
 
st.subheader("🔍 Define tu perfil psicológico")
 
col1, col2, col3 = st.columns(3)
 
with col1:
    energia = st.selectbox("⚡ Energía", ["baja", "media", "alta"])
 
with col2:
    estres = st.selectbox("😵 Estrés", ["bajo", "medio", "alto"])
 
with col3:
    sociabilidad = st.selectbox("👥 Sociabilidad", ["baja", "media", "alta"])
 
dias_viaje = st.slider("📅 Número de días del viaje", min_value=1, max_value=5, value=3)
 
st.markdown("")
 
if st.button("✨ Generar viaje"):
    perfil = clasificar_perfil(energia, estres, sociabilidad)
    actividades = generar_actividades(perfil, dias_viaje)
    actividades_final = ajustar_social(actividades, sociabilidad)
    destino = generar_destino(perfil)
    tabla = crear_tabla(actividades_final)
 
    st.markdown("---")
    st.success("🎉 Tu viaje personalizado está listo")
    st.subheader("🌍 Destino recomendado")
    st.markdown(f"## ✈️ {destino}")
    st.subheader("📅 Plan de actividades")
    st.table(tabla)
    st.subheader("🧠 Análisis inteligente")
    st.markdown(f"""
**Perfil detectado:** `{perfil}`
 
- ⚡ Energía: **{energia}**
- 😵 Estrés: **{estres}**
- 👥 Sociabilidad: **{sociabilidad}**
- 📅 Días de viaje: **{dias_viaje}**
 
💡 Este viaje está diseñado para:
- Ajustarse a tu nivel de energía
- Reducir o canalizar tu estrés
- Adaptarse a tu forma de socializar
- Crear experiencias acordes a tu personalidad
 
👉 Así consigues una experiencia más personalizada y equilibrada.
""")
 
st.markdown("---")
st.caption("Zentra © 2026 - Sistema Inteligente de Recomendación de Viajes")
 
