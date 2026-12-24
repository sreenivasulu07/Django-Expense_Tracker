from tracker.models import RequestLogs


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Log the request details before processing the view

        request_information = request
        # print(f"Request Info: {vars(request_information)}")

        RequestLogs.objects.create(
                request_info = vars(request_information),
                request_type = request_information.META.get('REQUEST_TYPE', ''),
                request_method = request_information.META.get('REQUEST_METHOD', ''),
            )

        return self.get_response(request)