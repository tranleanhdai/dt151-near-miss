"""Only for isolated local QA; never use as deployment settings."""
from .settings import *  # noqa: F403
if not os.environ.get('DT151_QA') == '1' or not os.environ.get('DT151_DB'):
    raise ImproperlyConfigured('QA requires DT151_QA=1 and an explicit isolated database')
DEBUG = False
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', 'testserver']
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
CSRF_FAILURE_VIEW = 'config.qa_settings.csrf_failure'
MIDDLEWARE = MIDDLEWARE + ['config.qa_settings.ExceptionDiagnostics']

def csrf_failure(request, reason=''):
    from django.http import JsonResponse
    return JsonResponse({'csrf_reason': reason}, status=403)

class ExceptionDiagnostics:
    def __init__(self, get_response):
        self.get_response = get_response
    def __call__(self, request):
        return self.get_response(request)
    def process_exception(self, request, exception):
        import json
        target = os.environ.get('DT151_QA_ERRORS')
        if target:
            with open(target, 'a', encoding='utf-8') as handle:
                handle.write(json.dumps({'type':type(exception).__name__, 'sqlite_locked':'database is locked' in str(exception).lower()})+'\n')
# Capacity mode bypasses rejection thresholds, not the rate-limiter database work.
if os.environ.get('DT151_QA_CAPACITY') == '1':
    SUBMIT_LIMIT = 1000000
    LOOKUP_LIMIT = 1000000
