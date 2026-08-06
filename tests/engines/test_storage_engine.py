from engines.storage.storage_engine import StorageEngine


def test_storage_engine(tmp_path):

    engine = StorageEngine()

    engine.folder = tmp_path

    engine.save(
        "match_1",
        {
            "prediction": "1-0",
        },
    )

    assert (tmp_path / "match_1.json").exists()
