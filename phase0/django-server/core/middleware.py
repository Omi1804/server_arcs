import time
import uuid
import logging

logger = logging.getLogger("request_logger")

class RequestIdMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request_id = str(uuid.uuid4())

        request.request_id = request_id
        response = self.get_response(request)

        response["X-Request-ID"] = request_id
        return response


class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration_ms = round((time.time() - start_time) * 1000, 2)

        logger.info(
            "%s %s %s %sms request_id=%s ip=%s",
            request.method,
            request.get_full_path(),
            response.status_code,
            duration_ms,
            getattr(request, "request_id", "-"),
            get_client_ip(request),
        )

        return response




def get_client_ip(request):
    x_forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")

    if x_forwarded_for:
        ip = x_forwarded_for.split(",")[0]
    else:
        ip = request.META.get("REMOTE_ADDR")

    return ip