from setuptools import setup, find_packages

setup(
    name="category-product-api",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[],
    entry_points={
        "paste.app_factory": [
            "main = category_product_api:main",
        ],
        "console_scripts": [
            "initialize-db = category_product_api.scripts.initialize_db:main",
        ],
    },
)
