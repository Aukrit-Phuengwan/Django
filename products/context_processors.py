from .translations import TRANSLATIONS


def language_context(request):
    lang = request.session.get('lang', 'th')
    return {
        'lang': lang,
        't': TRANSLATIONS.get(lang, TRANSLATIONS['th']),
    }
