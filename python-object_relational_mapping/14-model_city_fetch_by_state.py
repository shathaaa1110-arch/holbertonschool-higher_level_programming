#!/usr/bin/python3
"""List city objects with their state names in city identifier order."""
import sys
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session
from model_state import Base, State
from model_city import City


if __name__ == "__main__":
    engine = create_engine(
        URL.create(
            "mysql+mysqldb", username=sys.argv[1], password=sys.argv[2],
            host="localhost", port=3306, database=sys.argv[3]
        ),
        pool_pre_ping=True
    )
    session = Session(engine)
    try:
        rows = session.query(State.name, City.id, City.name).join(
            City, State.id == City.state_id
        ).order_by(City.id).all()
        for state_name, city_id, city_name in rows:
            print("{}: ({}) {}".format(state_name, city_id, city_name))
    finally:
        session.close()
        engine.dispose()
