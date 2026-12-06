def includeme(config):
    config.add_route("home", "/")

    config.add_route(
        "categories",
        "/api/v1/categories"
    )

    config.add_route(
        "category",
        r"/api/v1/categories/{id:\d+}"
    )

    config.add_route(
        "products",
        "/api/v1/products"
    )

    config.add_route(
        "product",
        r"/api/v1/products/{id:\d+}"
    )

    config.add_route(
        "cors",
        "/{path:.*}",
        request_method="OPTIONS"
    )
