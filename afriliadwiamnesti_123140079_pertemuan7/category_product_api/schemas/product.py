from marshmallow import Schema, fields, validate


class ProductSchema(Schema):
    id = fields.Integer(dump_only=True)

    name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=100)
    )

    description = fields.String(
        allow_none=True,
        validate=validate.Length(max=500)
    )

    price = fields.Float(
        required=True,
        validate=validate.Range(min=0.01)
    )

    sku = fields.String(
        required=True,
        validate=validate.Length(min=5, max=50)
    )

    stock = fields.Integer(
        validate=validate.Range(min=0)
    )

    category_id = fields.Integer(
        required=True,
        validate=validate.Range(min=1)
    )

    is_active = fields.Boolean()

    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class ProductCreateSchema(ProductSchema):
    pass


class ProductUpdateSchema(Schema):
    name = fields.String(
        validate=validate.Length(min=2, max=100)
    )

    description = fields.String(
        allow_none=True,
        validate=validate.Length(max=500)
    )

    price = fields.Float(
        validate=validate.Range(min=0.01)
    )

    stock = fields.Integer(
        validate=validate.Range(min=0)
    )

    category_id = fields.Integer(
        validate=validate.Range(min=1)
    )

    is_active = fields.Boolean()
