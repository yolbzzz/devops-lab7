import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


@pytest.fixture()
def client(tmp_path, monkeypatch):
    for key in ("DB_ADDR", "DB_USER", "DB_PASSWORD", "DB_NAME"):
        monkeypatch.setenv(key, "test")

    from user_backend.__main__ import app
    from user_backend.db import session as db_session
    from user_backend.models.base import Base
    from user_backend.models.user import User

    test_engine = create_engine(
        f"sqlite:///{tmp_path / 'test.db'}",
        connect_args={"check_same_thread": False},
    )
    testing_session_local = sessionmaker(
        autocommit=False, autoflush=False, bind=test_engine
    )

    Base.metadata.create_all(bind=test_engine)

    with testing_session_local() as db:
        db.add_all(
            [
                User(name="Ivan Ivanov", age=25, male=True),
                User(name="Anna Petrova", age=22, male=False),
            ]
        )
        db.commit()

    monkeypatch.setattr(db_session, "engine", test_engine)
    monkeypatch.setattr(db_session, "_session", testing_session_local)

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        test_engine.dispose()
