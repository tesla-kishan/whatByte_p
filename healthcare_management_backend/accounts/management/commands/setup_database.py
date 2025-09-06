from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import connection
from django.conf import settings


class Command(BaseCommand):
    help = 'Setup database and create initial data'

    def handle(self, *args, **options):
        self.stdout.write('Setting up database...')
        
        # Create database if it doesn't exist (PostgreSQL specific)
        if 'postgresql' in settings.DATABASES['default']['ENGINE']:
            db_name = settings.DATABASES['default']['NAME']
            db_user = settings.DATABASES['default']['USER']
            db_host = settings.DATABASES['default']['HOST']
            db_port = settings.DATABASES['default']['PORT']
            
            self.stdout.write(f'Creating database {db_name} if it doesn\'t exist...')
            
            # Connect to postgres database to create our database
            try:
                import psycopg2
                from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
                
                conn = psycopg2.connect(
                    host=db_host,
                    port=db_port,
                    user=db_user,
                    database='postgres'  # Connect to default postgres database
                )
                conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
                cursor = conn.cursor()
                
                # Check if database exists
                cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
                exists = cursor.fetchone()
                
                if not exists:
                    cursor.execute(f'CREATE DATABASE "{db_name}"')
                    self.stdout.write(self.style.SUCCESS(f'Database {db_name} created successfully'))
                else:
                    self.stdout.write(f'Database {db_name} already exists')
                    
                cursor.close()
                conn.close()
                
            except ImportError:
                self.stdout.write(self.style.ERROR('psycopg2 not installed. Please install it or use SQLite for development.'))
                self.stdout.write('Run: pip install psycopg2-binary')
                return
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'Error creating database: {e}'))
                self.stdout.write('Please create the database manually and run migrations')
        else:
            self.stdout.write('Using SQLite database (development mode)')
        
        # Run migrations
        self.stdout.write('Running migrations...')
        call_command('makemigrations')
        call_command('migrate')
        
        # Create superuser if it doesn't exist
        from django.contrib.auth import get_user_model
        User = get_user_model()
        
        if not User.objects.filter(is_superuser=True).exists():
            self.stdout.write('Creating superuser...')
            call_command('createsuperuser')
        else:
            self.stdout.write('Superuser already exists')
        
        self.stdout.write(self.style.SUCCESS('Database setup completed successfully!'))
