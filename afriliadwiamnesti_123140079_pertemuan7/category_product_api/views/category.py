from marshmallow import ValidationError

from pyramid.view import view_config

from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
    HTTPNoContent
)

from ..services.category import CategoryService

from ..schemas.category import (
    CategorySchema,
    CategoryCreateSchema,
    CategoryUpdateSchema
)


def read_json(request):
    try:
        return request.json_body

    except (ValueError, AttributeError):
        raise HTTPBadRequest(
            json={
                "errors": {
                    "body": ["Invalid JSON payload"]
                }
            }
        )


@view_config(
    route_name="categories",
    request_method="GET",
    renderer="json"
)
def get_categories(request):

    categories = CategoryService.get_all(
        request.dbsession
    )

    return CategorySchema(many=True).dump(categories)


@view_config(
    route_name="categories",
    request_method="POST",
    renderer="json"
)
def create_category(request):

    try:
        data = CategoryCreateSchema().load(
            read_json(request)
        )

    except ValidationError as err:
        raise HTTPBadRequest(
            json={"errors": err.messages}
        )

    if CategoryService.get_by_name(
        request.dbsession,
        data["name"]
    ):
        raise HTTPBadRequest(
            json={
                "errors": {
                    "name": ["Category name already exists"]
                }
            }
        )

    item = CategoryService.create(
        request.dbsession,
        data
    )

    request.response.status = 201

    return CategorySchema().dump(item)


@view_config(
    route_name="category",
    request_method="GET",
    renderer="json"
)
def get_category(request):

    category_id = int(request.matchdict["id"])

    item = CategoryService.get_by_id(
        request.dbsession,
        category_id
    )

    if not item or not item.is_active:
        raise HTTPNotFound(
            json={"error": "Category not found"}
        )

    return CategorySchema().dump(item)


@view_config(
    route_name="category",
    request_method="PUT",
    renderer="json"
)
def update_category(request):

    category_id = int(request.matchdict["id"])

    item = CategoryService.get_by_id(
        request.dbsession,
        category_id
    )

    if not item or not item.is_active:
        raise HTTPNotFound(
            json={"error": "Category not found"}
        )

    try:
        data = CategoryUpdateSchema().load(
            read_json(request)
        )

    except ValidationError as err:
        raise HTTPBadRequest(
            json={"errors": err.messages}
        )

    if "name" in data:

        duplicate = CategoryService.get_by_name(
            request.dbsession,
            data["name"]
        )

        if duplicate and duplicate.id != item.id:
            raise HTTPBadRequest(
                json={
                    "errors": {
                        "name": ["Category name already exists"]
                    }
                }
            )

    updated = CategoryService.update(
        request.dbsession,
        item,
        data
    )

    return CategorySchema().dump(updated)


@view_config(
    route_name="category",
    request_method="DELETE"
)
def delete_category(request):

    category_id = int(request.matchdict["id"])

    item = CategoryService.get_by_id(
        request.dbsession,
        category_id
    )

    if not item or not item.is_active:
        raise HTTPNotFound(
            json={"error": "Category not found"}
        )

    CategoryService.delete(
        request.dbsession,
        item
    )

    return HTTPNoContent()
