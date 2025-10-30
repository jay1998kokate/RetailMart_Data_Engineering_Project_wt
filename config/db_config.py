from sqlalchemy import create_engine

def get_db_connection():
    USER = 'postgres'
    PASSWORD = 'admin'  # 🔒 replace with your actual password
    HOST = 'localhost'
    PORT = '5432'
    DATABASE = 'retailmart_db'

    engine = create_engine(f'postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}')
    return engine
