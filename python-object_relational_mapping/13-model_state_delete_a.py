#!/usr/bin/python3
"""Delete every state whose name contains the letter a."""
import sys
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import Session
from model_state import Base, State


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
        states = session.query(State).filter(State.name.like("%a%"))
        for state in states.all():
            session.delete(state)
        session.commit()
    finally:
        session.close()
        engine.dispose()
