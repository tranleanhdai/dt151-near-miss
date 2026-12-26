import secrets
from pathlib import Path
root = Path(__file__).resolve().parent.parent
path = root / '.env'
if not path.exists():
    path.write_text('DJANGO_SECRET_KEY=' + secrets.token_urlsafe(64) + '\nDJANGO_DEBUG=1\nDJANGO_ALLOWED_HOSTS=127.0.0.1,localhost\nDJANGO_SECURE_SSL_REDIRECT=0\n', encoding='utf-8')
    print('Created local .env (secret not displayed).')
else:
    print('Existing .env preserved.')
