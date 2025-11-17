"""Tests for Pydantic models."""

from datetime import datetime

import pytest
from pydantic import ValidationError

from src.models import ExampleModel


class TestExampleModel:
    """Tests for ExampleModel."""

    def test_create_valid_model(self):
        """Test creating a valid model."""
        model = ExampleModel(
            name="Test Item",
            description="A test description",
            value=42.0,
            tags=["test", "example"],
        )
        assert model.name == "Test Item"
        assert model.description == "A test description"
        assert model.value == 42.0
        assert model.tags == ["test", "example"]
        assert isinstance(model.created_at, datetime)

    def test_create_minimal_model(self):
        """Test creating a model with minimal required fields."""
        model = ExampleModel(name="Minimal", value=0.0)
        assert model.name == "Minimal"
        assert model.description is None
        assert model.value == 0.0
        assert model.tags == []

    def test_name_validation(self):
        """Test name field validation."""
        # Empty name should fail
        with pytest.raises(ValidationError) as exc_info:
            ExampleModel(name="", value=1.0)
        error_str = str(exc_info.value).lower()
        assert "at least 1 character" in error_str or "string_too_short" in error_str

    def test_value_validation(self):
        """Test value field validation."""
        # Negative value should fail
        with pytest.raises(ValidationError) as exc_info:
            ExampleModel(name="Test", value=-1.0)
        assert "greater than or equal to 0" in str(exc_info.value).lower()

    def test_string_representation(self):
        """Test string representation of the model."""
        model = ExampleModel(name="Test", value=100.5)
        assert str(model) == "Test (value: 100.5)"

    def test_model_validation_on_assignment(self):
        """Test that validation occurs on assignment."""
        model = ExampleModel(name="Test", value=10.0)
        # This should work
        model.value = 20.0
        assert model.value == 20.0

        # This should fail
        with pytest.raises(ValidationError):
            model.value = -5.0
