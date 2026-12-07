from django.contrib.auth.middleware import LoginRequiredMiddleware


class WebLoginRequiredMiddleware(LoginRequiredMiddleware):
    """Exige login nas telas web (templates).

    Ficam de fora:
    - a API REST e o token, que já são protegidos pelo DRF (Authorization: Token ...);
    - o admin, que tem o próprio login;
    - os arquivos estáticos e de mídia.
    """

    EXEMPT_PREFIXES = ('/api/', '/token-autenticacao/', '/admin/', '/static/', '/media/')

    def process_view(self, request, view_func, view_args, view_kwargs):
        if request.path.startswith(self.EXEMPT_PREFIXES):
            return None
        return super().process_view(request, view_func, view_args, view_kwargs)
