from django.http import HttpRequest, JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET

from apps.core.health import database_is_ready


@never_cache
@require_GET
def live(request: HttpRequest) -> JsonResponse:
    """The process is running. Deliberately does not touch the database."""
    return JsonResponse({"status": "ok"})


@never_cache
@require_GET
def ready(request: HttpRequest) -> JsonResponse:
    """The application can serve requests: database reachable and migrated."""
    if database_is_ready():
        return JsonResponse({"status": "ok"})
    return JsonResponse({"status": "unavailable"}, status=503)
