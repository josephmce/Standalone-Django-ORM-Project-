# PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'postgres',
        'USER': 'postgres',
        'PASSWORD': 'HHprRpgfiuGbonwtdsPn1Noj',
        'HOST': 'postgres',
        'PORT': '5432',
    }
}

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',

    'standalone',
]


SECRET_KEY = 'SECRET KEY for this Django Project'