
import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_valid_environment():
    config = Settings(app_env="development")

    assert config.app_env == "development"


def test_invalid_environment():
    with pytest.raises(ValidationError):
        Settings(app_env="banana")
