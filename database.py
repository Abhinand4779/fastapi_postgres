from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

URL_DATABASE = "postgresql+psycopg2://postgres:admin@127.0.0.1:5432/QuizApplicationYT"
engine=create_engine(URL_DATABASE)

SessionLocal=sessionmaker(autocommit=False,bind=engine)

Base=declarative_base()