import pytest

from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

from webtest import TestApp

from category_product_api import main

from category_product_api.models import Base


@pytest.fixture
def testapp():

    engine = create_engine(
        "sqlite://",
        connect_args={
            "check_same_thread": False
        },
        poolclass=StaticPool,
    )

    Base.metadata.create_all(engine)

    app = main(
        {},
        **{
            "sqlalchemy.url": "sqlite://",
            "dbengine": engine,
            "testing": "true",
        }
    )

    test_app = TestApp(app)

    yield test_app

    engine.dispose()
