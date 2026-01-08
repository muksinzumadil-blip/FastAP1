from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import create_engine
from sqlalchemy.ext.declarative import declarative_base

BD_URL = 'postgresql://postgres:Muhsin@localhost/fast_api_1'
engine = create_engine(BD_URL)


SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()