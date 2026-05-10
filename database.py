from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
#SQLLITE DATA BASE ADDRESS
DATABASE_SQLLITE_URL = "sqlite:///./EmployeeManagementRESTAPI.db"

#DATABASE_MYSQL_URL = "mysql+pymysql://<username>:<password>@<host>/<database_name>"
#DATABASE_POSTGRESQL_URL = "postgresql+psycopg2://<username>:<password>@<host>/<database_name>"
#DATABASE_ORACLE_URL = "oracle+cx_oracle://<username>:<password>@<host>:<port>/<database_name>"
#DATABASE_URL = "postgresql+psycopg2://admin:secret123@db.company.com/production_db"

engine = create_engine(DATABASE_SQLLITE_URL, connect_args={"check_same_thread": False})

sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()



