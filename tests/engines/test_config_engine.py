from engines.config.config_engine import ConfigEngine


def test_config_engine():

    config = ConfigEngine()

    assert config.environment is not None
    assert isinstance(config.football_data_key, str)
    assert isinstance(config.api_football_key, str)
