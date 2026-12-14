from django.http import HttpResponseForbidden
from django.utils.deprecation import MiddlewareMixin

from main.models import UserViewAccess


class ViewAccessMiddleware(MiddlewareMixin):
    def process_view(self, request, view_func, view_args, view_kwargs):
        if not request.user.is_authenticated or request.user.is_superuser:
            return None

        access = UserViewAccess.objects.filter(user_id=request.user.pk).only('allowed_views').first()
        if access is None:
            return None

        view_name = getattr(request.resolver_match, 'view_name', None)
        if view_name in {'main:home', 'main:logoutuser'}:
            return None
        if view_name not in access.allowed_views:
            return HttpResponseForbidden('Vous n’avez pas accès à cette page.')

        return None
