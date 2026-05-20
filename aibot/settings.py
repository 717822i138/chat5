import sys

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': '/tmp/db.sqlite3' if 'vercel' in sys.argv or os.environ.get('VERCEL') else BASE_DIR / 'db.sqlite3',
    }
}
