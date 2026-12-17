# Mapowanie obiektowo-relacyjne (ang. Object-Relational Mapping – ORM) – sposób
# odwzorowania obiektowej architektury systemu
# informatycznego na bazę danych (lub inny element systemu) o relacyjnym charakterze.

# peewe, sqlalchemy
# django orm
# pip install sqlalchemy
from sqlalchemy import Column, Integer, String, ForeignKey, create_engine
from sqlalchemy.orm import relationships, sessionmaker, declarative_base

engine = create_engine('sqlite:///moja_baza.db', echo=True)
Base = declarative_base()


# model, encja
class Person(Base):
    __tablename__ = "person"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(String)

    def __repr__(self) -> str:
        return f"{self.name}"


Base.metadata.create_all(engine)
# CREATE TABLE person (
# 	id INTEGER NOT NULL,
# 	name VARCHAR,
# 	age VARCHAR,
# 	PRIMARY KEY (id)
# )

Session = sessionmaker(bind=engine)
session = Session()

person = Person(name="Radek", age="23")
session.add(person)
session.commit()
# INSERT INTO person (name, age) VALUES (?, ?), ('Radek', '23')

persons = session.query(Person).all()
print(persons)
# SELECT person.id AS person_id, person.name AS person_name, person.age AS person_age
# FROM person

for p in persons:
    print(p.name, p.age)
# Radek 23
# Radek 23
# Radek 23