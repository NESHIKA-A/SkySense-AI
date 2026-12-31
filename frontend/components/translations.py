
import streamlit as st

TRANSLATIONS = {
    "English": {
        "home": "Home",
        "live_weather": "Live Weather",
        "ai_forecast": "AI Forecast",
        "alerts": "Alerts",
        "analytics": "Analytics",
        "city_comparison": "City Comparison",
        "reports": "Reports",
        "settings": "Settings",
        "weather_map": "Weather Map",
        "search_city": "Search City",
        "enter_city": "Enter your city name...",
        "current_weather": "Current Weather",
        "humidity": "Humidity",
        "wind_speed": "Wind Speed",
        "pressure": "Pressure",
        "explore": "Explore SkySense AI",
        "language": "Application Language",
        "save": "Save My Settings"
    },

    "Tamil": {
        "home": "முகப்பு",
        "live_weather": "நேரடி வானிலை",
        "ai_forecast": "AI வானிலை கணிப்பு",
        "alerts": "எச்சரிக்கைகள்",
        "analytics": "பகுப்பாய்வு",
        "city_comparison": "நகர ஒப்பீடு",
        "reports": "அறிக்கைகள்",
        "settings": "அமைப்புகள்",
        "weather_map": "வானிலை வரைபடம்",
        "search_city": "நகரத்தைத் தேடுங்கள்",
        "enter_city": "நகரத்தின் பெயரை உள்ளிடவும்...",
        "current_weather": "தற்போதைய வானிலை",
        "humidity": "ஈரப்பதம்",
        "wind_speed": "காற்றின் வேகம்",
        "pressure": "காற்றழுத்தம்",
        "explore": "SkySense AI-ஐ ஆராயுங்கள்",
        "language": "பயன்பாட்டு மொழி",
        "save": "அமைப்புகளைச் சேமிக்கவும்"
    },

    "Hindi": {
        "home": "होम",
        "live_weather": "लाइव मौसम",
        "ai_forecast": "AI मौसम पूर्वानुमान",
        "alerts": "अलर्ट",
        "analytics": "विश्लेषण",
        "city_comparison": "शहर तुलना",
        "reports": "रिपोर्ट",
        "settings": "सेटिंग्स",
        "weather_map": "मौसम मानचित्र",
        "search_city": "शहर खोजें",
        "enter_city": "शहर का नाम दर्ज करें...",
        "current_weather": "वर्तमान मौसम",
        "humidity": "नमी",
        "wind_speed": "हवा की गति",
        "pressure": "वायुदाब",
        "explore": "SkySense AI एक्सप्लोर करें",
        "language": "ऐप की भाषा",
        "save": "सेटिंग्स सेव करें"
    },

    "French": {
        "home": "Accueil",
        "live_weather": "Météo en direct",
        "ai_forecast": "Prévisions IA",
        "alerts": "Alertes",
        "analytics": "Analyses",
        "city_comparison": "Comparaison des villes",
        "reports": "Rapports",
        "settings": "Paramètres",
        "weather_map": "Carte météo",
        "search_city": "Rechercher une ville",
        "enter_city": "Entrez le nom de la ville...",
        "current_weather": "Météo actuelle",
        "humidity": "Humidité",
        "wind_speed": "Vitesse du vent",
        "pressure": "Pression",
        "explore": "Explorer SkySense AI",
        "language": "Langue de l'application",
        "save": "Enregistrer les paramètres"
    },

    "Spanish": {
        "home": "Inicio",
        "live_weather": "Clima en vivo",
        "ai_forecast": "Pronóstico IA",
        "alerts": "Alertas",
        "analytics": "Análisis",
        "city_comparison": "Comparación de ciudades",
        "reports": "Informes",
        "settings": "Configuración",
        "weather_map": "Mapa meteorológico",
        "search_city": "Buscar ciudad",
        "enter_city": "Ingrese el nombre de la ciudad...",
        "current_weather": "Clima actual",
        "humidity": "Humedad",
        "wind_speed": "Velocidad del viento",
        "pressure": "Presión",
        "explore": "Explorar SkySense AI",
        "language": "Idioma de la aplicación",
        "save": "Guardar configuración"
    },

    "German": {
        "home": "Startseite",
        "live_weather": "Live-Wetter",
        "ai_forecast": "KI-Wettervorhersage",
        "alerts": "Warnungen",
        "analytics": "Analysen",
        "city_comparison": "Städtevergleich",
        "reports": "Berichte",
        "settings": "Einstellungen",
        "weather_map": "Wetterkarte",
        "search_city": "Stadt suchen",
        "enter_city": "Stadtnamen eingeben...",
        "current_weather": "Aktuelles Wetter",
        "humidity": "Luftfeuchtigkeit",
        "wind_speed": "Windgeschwindigkeit",
        "pressure": "Luftdruck",
        "explore": "SkySense AI entdecken",
        "language": "App-Sprache",
        "save": "Einstellungen speichern"
    }
}


def t(key):
    language = st.session_state.get("language", "English")

    selected_language = TRANSLATIONS.get(
        language,
        TRANSLATIONS["English"]
    )

    return selected_language.get(
        key,
        TRANSLATIONS["English"].get(key, key)
    )
