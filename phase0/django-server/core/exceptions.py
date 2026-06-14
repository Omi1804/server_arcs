from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

# Expected business/API failures  → raise DRF exceptions
# Expected endpoint-specific states → return Response manually
# Unexpected bugs/system failures → let global handler catch them

def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    request = context.get("request")
    request_id = getattr(request, "request_id", None) if request else None

    if response is not None:
        original_errors = response.data
        message = "Something went wrong"

        if isinstance(original_errors, dict):
            if "detail" in original_errors:
                message = str(original_errors["detail"])
            else:
                first_error = next(iter(original_errors.values()), None)

                if isinstance(first_error, list) and first_error:
                    message = str(first_error[0])
                elif isinstance(first_error, dict):
                    message = "Validation error"
                elif first_error:
                    message = str(first_error)

        response.data = {
            "success": False,
            "message": message,
            "errors": original_errors,
            "status_code": response.status_code,
            "request_id": request_id,
        }

        return response

    return Response(
        {
            "success": False,
            "message": "Internal server error",
            "errors": None,
            "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
            "request_id": request_id,
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )