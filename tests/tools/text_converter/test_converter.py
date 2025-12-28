"""Tests for text converter tool."""

import pytest
from tools.text_converter import (
    convert_to_uppercase,
    convert_to_lowercase,
    convert_to_title_case,
    convert_to_snake_case,
    convert_to_kebab_case,
    convert_to_camel_case,
    convert_to_pascal_case,
)


def test_convert_to_uppercase() -> None:
    """Test uppercase conversion."""
    assert convert_to_uppercase("hello world") == "HELLO WORLD"
    assert convert_to_uppercase("Hello World") == "HELLO WORLD"


def test_convert_to_lowercase() -> None:
    """Test lowercase conversion."""
    assert convert_to_lowercase("HELLO WORLD") == "hello world"
    assert convert_to_lowercase("Hello World") == "hello world"


def test_convert_to_title_case() -> None:
    """Test title case conversion."""
    assert convert_to_title_case("hello world") == "Hello World"
    assert convert_to_title_case("HELLO WORLD") == "Hello World"


def test_convert_to_snake_case() -> None:
    """Test snake_case conversion."""
    assert convert_to_snake_case("Hello World") == "hello_world"
    assert convert_to_snake_case("hello-world") == "hello_world"
    assert convert_to_snake_case("hello world") == "hello_world"


def test_convert_to_kebab_case() -> None:
    """Test kebab-case conversion."""
    assert convert_to_kebab_case("Hello World") == "hello-world"
    assert convert_to_kebab_case("hello_world") == "hello-world"
    assert convert_to_kebab_case("hello world") == "hello-world"


def test_convert_to_camel_case() -> None:
    """Test camelCase conversion."""
    assert convert_to_camel_case("hello world") == "helloWorld"
    assert convert_to_camel_case("hello_world") == "helloWorld"
    assert convert_to_camel_case("hello-world") == "helloWorld"


def test_convert_to_pascal_case() -> None:
    """Test PascalCase conversion."""
    assert convert_to_pascal_case("hello world") == "HelloWorld"
    assert convert_to_pascal_case("hello_world") == "HelloWorld"
    assert convert_to_pascal_case("hello-world") == "HelloWorld"
