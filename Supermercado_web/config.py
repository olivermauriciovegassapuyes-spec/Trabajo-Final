import os 

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "Localhost"),
    "port":os.getenv("DB_PORT", "5432")
    "user": os.getenv("DB_USER","postgres")
    "database": os.getenv("DB_NAME", "supermercado"),
    "passaword": os.getenv("DB_PASSWORD", "oliver2008"),
}

SECRET_KEY= os.getenv("SECRET_KEY", "OWEFUWF39203832HRHH8237U33BC")
APP_NAME = "Supermercado Online"

DEBUG_NAME = os.getenv("DEBUG_MODE", "True")
