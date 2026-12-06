def test_create_and_get_category(testapp):

    response = testapp.post_json(
        "/api/v1/categories",
        {
            "name": "Makanan",
            "description": "Kategori makanan"
        },
        status=201
    )

    category_id = response.json["id"]

    detail = testapp.get(
        f"/api/v1/categories/{category_id}"
    )

    assert detail.status_code == 200
    assert detail.json["name"] == "Makanan"


def test_create_and_get_product(testapp):

    category_response = testapp.post_json(
        "/api/v1/categories",
        {
            "name": "Elektronik"
        },
        status=201
    )

    category_id = category_response.json["id"]

    product_response = testapp.post_json(
        "/api/v1/products",
        {
            "name": "Laptop",
            "description": "Laptop untuk kuliah",
            "price": 7500000,
            "sku": "LPTOP001",
            "stock": 5,
            "category_id": category_id
        },
        status=201
    )

    product_id = product_response.json["id"]

    detail = testapp.get(
        f"/api/v1/products/{product_id}"
    )

    assert detail.status_code == 200
    assert detail.json["sku"] == "LPTOP001"
    assert detail.json["category_id"] == category_id


def test_product_validation_rejects_negative_price(testapp):

    category_response = testapp.post_json(
        "/api/v1/categories",
        {
            "name": "Aksesoris"
        },
        status=201
    )

    response = testapp.post(
        "/api/v1/products",
        {
            "name": "Mouse",
            "price": -100,
            "sku": "MOUSE001",
            "stock": 2,
            "category_id": category_response.json["id"]
        },
        status=400
    )

    assert "errors" in response.json
