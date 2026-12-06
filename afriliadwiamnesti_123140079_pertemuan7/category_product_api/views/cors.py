from pyramid.view import view_config


@view_config(
    route_name="cors",
    renderer="json"
)
def cors_options_view(request):

    return {}
