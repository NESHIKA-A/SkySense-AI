LANGUAGES = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "Telugu": "te",
    "Malayalam": "ml",
    "Kannada": "kn",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja"
}


def get_supported_languages():
    return list(LANGUAGES.keys())


def get_language_code(language):
    return LANGUAGES.get(language, "en")


def get_translation(text, language):

    translations = {
        "Welcome to SkySense AI": {
            "Tamil": "SkySense AI-க்கு வரவேற்கிறோம்",
            "Hindi": "SkySense AI में आपका स्वागत है"
        },
        "Live Weather": {
            "Tamil": "நேரடி வானிலை",
            "Hindi": "लाइव मौसम"
        },
        "Weather Forecast": {
            "Tamil": "வானிலை முன்னறிவிப்பு",
            "Hindi": "मौसम पूर्वानुमान"
        }
    }

    return translations.get(text, {}).get(language, text)