from providers.shared.provider_router import ProviderRouter


def test_router_creation():

    router = ProviderRouter()

    assert router.primary() is not None
    assert router.fallback() is not None
