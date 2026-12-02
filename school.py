from sqlalchemy import create_engine , Column , Integer , String
from sqlalchemy.orm import declarative_base , sessionmaker

engine = create_engine("sqlite:///school.db")
Base = declarative_base()

class StudentsDB(Base):
    __tablename__ = "students"

    id = Column(Integer , primary_key=True)
    name = Column(String)
    age = Column(Integer)

Base.metadata.create_all(engine)

Session  = sessionmaker(bind=engine)
session  = Session()

'''student = StudentsDB(name="natasha",age=19)
session.add(student)
session.commit()

print("Student saved")
'''
all_students = session.query(StudentsDB).all()

for s in all_students:
    print(s.id , s.name , s.age)
    