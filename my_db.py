# vim: set fileencoding=utf-8 :
# import secret

"""Database access abstraction module"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, DateTime, PickleType, JSON
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func

engine = create_engine("sqlite:///database.sqlite3", echo=False)
Session = sessionmaker(bind=engine)

Base = declarative_base()


class ComputerSoftware(Base):
    """SQL table for computer software. data field contains json as string"""

    __tablename__ = "computer_software"

    id = Column(Integer, primary_key=True)
    hostname = Column(String, nullable=False)
    ip = Column(String, nullable=False)
    date = Column(DateTime, nullable=False, default=func.now())
    os_version = Column(String, nullable=False)
    kernel_version = Column(String, nullable=False)
    packagelist = Column(JSON, nullable=False)

    def __repr__(self):
        tmpl = "<Computer(hostname='%s' date='%s' ip='%s' packagelist='%s')>"
        return tmpl % (self.hostname, self.date, self.ip, self.packagelist)



Base.metadata.create_all(engine)
