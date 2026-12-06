from dotenv import load_dotenv

from alembic import context

from sqlalchemy import (
    engine_from_config,
    pool
)

from category_product_api.models import (
    Base,
    get_database_url,
    Category,
    Product
)


config = context.config

load_dotenv()

target_metadata = Base.metadata


def run_migrations_offline():

    url = get_database_url()

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"}
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():

    configuration = (
        config.get_section(
            config.config_ini_section
        ) or {}
    )

    configuration["sqlalchemy.url"] = get_database_url()

    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool
    )

    with connectable.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()

else:
    run_migrations_online()
