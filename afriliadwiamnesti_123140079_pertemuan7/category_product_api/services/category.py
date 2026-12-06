from ..models.category import Category


class CategoryService:

    @staticmethod
    def get_all(dbsession):
        return (
            dbsession.query(Category)
            .filter(Category.is_active.is_(True))
            .order_by(Category.id)
            .all()
        )

    @staticmethod
    def get_by_id(dbsession, category_id):
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_by_name(dbsession, name):
        return (
            dbsession.query(Category)
            .filter(Category.name == name)
            .first()
        )

    @staticmethod
    def create(dbsession, data):
        item = Category(**data)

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
