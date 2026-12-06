from ..models.product import Product
from ..models.category import Category


class ProductService:

    @staticmethod
    def get_all(dbsession):
        return (
            dbsession.query(Product)
            .filter(Product.is_active.is_(True))
            .order_by(Product.id)
            .all()
        )

    @staticmethod
    def get_by_id(dbsession, product_id):
        return dbsession.get(Product, product_id)

    @staticmethod
    def get_by_sku(dbsession, sku):
        return (
            dbsession.query(Product)
            .filter(Product.sku == sku)
            .first()
        )

    @staticmethod
    def category_is_active(dbsession, category_id):
        category = dbsession.get(Category, category_id)

        return bool(
            category and category.is_active
        )

    @staticmethod
    def create(dbsession, data):
        item = Product(**data)

        dbsession.add(item)
        dbsession.flush()

        return item

    @staticmethod
    def update(dbsession, item, data):
        for key, value in data.items():
            setattr(item, key, value)

        dbsession.flush()

        return item

    @staticmethod
    def delete(dbsession, item):
        item.is_active = False
        dbsession.flush()
