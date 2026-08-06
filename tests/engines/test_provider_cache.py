from providers.cache.cache import ProviderCache


def test_provider_cache(tmp_path):

    cache = ProviderCache(directory=str(tmp_path))

    cache.set(
        "test_key",
        {
            "value": 123,
        },
    )

    result = cache.get("test_key")

    assert result["value"] == 123
