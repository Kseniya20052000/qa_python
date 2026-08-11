
import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    """Фикстура — экземпляр BooksCollector для тестов"""
    return BooksCollector()