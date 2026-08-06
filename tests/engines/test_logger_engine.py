from engines.logger.logger_engine import LoggerEngine


def test_logger_engine(tmp_path):

    engine = LoggerEngine()

    engine.folder = tmp_path

    engine.log("test message")

    log_file = tmp_path / "vargpt.log"

    assert log_file.exists()

    assert "test message" in log_file.read_text(encoding="utf-8")
