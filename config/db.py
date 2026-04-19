import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SQLITE = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

POSTGRESQL = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'march_dev',
        'USER': 'postgres',
        'PASSWORD': '123456',
        'HOST': 'localhost',
        'PORT': '5432'
    }
}

# mysqlclient

MYSQL_DEV = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'march',
        'USER': 'root',
        #'PASSWORD': 'March.123456',
        'PASSWORD': 'Mau.123456',
        'HOST': 'localhost',
        'PORT': '3306',
        'TIME_ZONE' : 'America/Santiago',
        'OPTIONS': {
            'sql_mode': 'traditional',
        }
    }
}

MYSQL_PRO = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'march_pro',
        'USER': 'root',
        'PASSWORD': '123456',
        'HOST': 'localhost',
        'PORT': '3306',
        'TIME_ZONE' : 'America/Santiago',
        'OPTIONS': {
            'sql_mode': 'traditional',
        }
    }
}

MYSQL_TEST = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'march_test',
        'USER': 'root',
        'PASSWORD': 'March.123456',
        'HOST': 'localhost',
        'PORT': '3306',
        'TIME_ZONE' : 'America/Santiago',
        'OPTIONS': {
            'sql_mode': 'traditional',
        }
    }
}



MONGODB = {
       'default': {
           'ENGINE': 'djongo',
           'NAME': 'db',
       }
   }
