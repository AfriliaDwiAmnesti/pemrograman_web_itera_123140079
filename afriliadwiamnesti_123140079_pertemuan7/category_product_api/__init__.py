from dotenv import load_dotenv
from pyramid.config import Configurator
from pyramid.events import NewResponse
from pyramid.renderers import JSON

from .models import get_database_url


def add_cors_headers(event):
    event.response.headers.update({
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
        "Access-Control-Allow-Headers": (
            "Origin, Content-Type, Accept, Authorization"
        ),
        "Access-Control-Max-Age": "1728000",
    })


def main(global_config, **settings):
    load_dotenv()

    if (
        not settings.get("dbengine")
        and not settings.get("sqlalchemy.url", "").startswith("sqlite")
    ):
        settings["sqlalchemy.url"] = get_database_url()

    with Configurator(settings=settings) as config:
        config.add_renderer("json", JSON(indent=4))
        config.add_subscriber(add_cors_headers, NewResponse)
        config.include("pyramid_tm")
        config.include(".models")
        config.include(".routes")
        config.scan()

    return config.make_wsgi_app()
