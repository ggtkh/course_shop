from tastypie.authentication import ApiKeyAuthentication


class CustomAuthentication(ApiKeyAuthentication):
    def is_authenticated(self, request, **kwargs):
        if request.method == 'GET':  # при запросе GET, пропускается аутентификация  
            return True

        return super().is_authenticated(request, **kwargs)