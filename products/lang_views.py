from django.shortcuts import redirect


def switch_language(request, lang):
    if lang in ('th', 'en'):
        request.session['lang'] = lang
    return redirect(request.META.get('HTTP_REFERER', '/'))
