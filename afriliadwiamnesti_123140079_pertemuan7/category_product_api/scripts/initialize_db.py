from pyramid.paster import get_appsettings
from sqlalchemy import engine_from_config
from sqlalchemy.orm import sessionmaker

from ..models import get_database_url, Base
from ..models.category import Category
from ..models.product import Product


def main():

    settings = get_appsettings("development.ini")

    settings["sqlalchemy.url"] = get_database_url()

    engine = engine_from_config(
        settings,
        "sqlalchemy."
    )

    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)

    with Session.begin() as session:

        electronics = (
            session.query(Category)
            .filter_by(name="Elektronik")
            .first()
        )

        if not electronics:
            electronics = Category(
                name="Elektronik",
                description="Perangkat elektronik",
                is_active=True
            )

            session.add(electronics)
            session.flush()

        samples = [
            {
                "name": "Laptop Premium",
                "description": "Laptop untuk kebutuhan produktivitas",
                "price": 1299.99,
                "sku": "LP1001",
                "stock": 10,
                "category_id": electronics.id
            },
            {
                "name": "Smartphone Pro",
                "description": "Telepon pintar kelas profesional",
                "price": 899.99,
                "sku": "SP2002",
                "stock": 20,
                "category_id": electronics.id
            }
        ]

        for data in samples:

            existing = (
                session.query(Product)
                .filter_by(sku=data["sku"])
                .first()
            )

            if not existing:
                session.add(Product(**data))


if __name__ == "__main__":
    main()
