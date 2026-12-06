from marshmallow import ValidationError

from pyramid.view import view_config

from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPNotFound,
    HTTPNoContent
)

from ..services.product import ProductService

from ..schemas.product import (
    ProductSchema,
    ProductCreateSchema,
    ProductUpdateSchema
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
    route_name="products",
    request_method="GET",
    renderer="json"
)
def get_products(request):

    products = ProductService.get_all(
        request.dbsession
    )

    return ProductSchema(many=True).dump(products)


@view_config(
    route_name="products",
    request_method="POST",
    renderer="json"
)
def create_product(request):

    try:
        data = ProductCreateSchema().load(
            read_json(request)
        )

    except ValidationError as err:
        raise HTTPBadRequest(
            json={"errors": err.messages}
        )

    if ProductService.get_by_sku(
        request.dbsession,
        data["sku"]
    ):
        raise HTTPBadRequest(
            json={
                "errors": {
                    "sku": ["Product SKU already exists"]
                }
            }
        )

    if not ProductService.category_is_active(
        request.dbsession,
        data["category_id"]
    ):
        raise HTTPBadRequest(
            json={
                "errors": {
                    "category_id": ["Active category not found"]
                }
            }
        )

    item = ProductService.create(
        request.dbsession,
        data
    )

    request.response.status = 201

    return ProductSchema().dump(item)


@view_config(
    route_name="product",
    request_method="GET",
    renderer="json"
)
def get_product(request):

    product_id = int(request.matchdict["id"])

    item = ProductService.get_by_id(
        request.dbsession,
        product_id
    )

    if not item or not item.is_active:
        raise HTTPNotFound(
            json={"error": "Product not found"}
        )

    return ProductSchema().dump(item)


@view_config(
    route_name="product",
    request_method="PUT",
    renderer="json"
)
def update_product(request):

    product_id = int(request.matchdict["id"])

    item = ProductService.get_by_id(
        request.dbsession,
        product_id
    )

    if not item or not item.is_active:
        raise HTTPNotFound(
            json={"error": "Product not found"}
        )

    try:
        data = ProductUpdateSchema().load(
            read_json(request)
        )

    except ValidationError as err:
        raise HTTPBadRequest(
            json={"errors": err.messages}
        )

    if (
        "category_id" in data
        and not ProductService.category_is_active(
            request.dbsession,
            data["category_id"]
        )
    ):
        raise HTTPBadRequest(
            json={
                "errors": {
                    "category_id": ["Active category not found"]
                }
            }
        )

    updated = ProductService.update(
        request.dbsession,
        item,
        data
    )

    return ProductSchema().dump(updated)


@view_config(
    route_name="product",
    request_method="DELETE"
)
def delete_product(request):

    product_id = int(request.matchdict["id"])

    item = ProductService.get_by_id(
        request.dbsession,
        product_id
    )

    if not item or not item.is_active:
        raise HTTPNotFound(
            json={"error": "Product not found"}
        )

    ProductService.delete(
        request.dbsession,
        item
    )

    return HTTPNoContent()
