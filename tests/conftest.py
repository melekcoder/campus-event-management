import os
import sys

import pytest

# Proje klasörünü import yoluna ekle (testler tests/ alt klasöründe)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_store import students, events, reservations  # noqa: E402


@pytest.fixture(autouse=True)
def clean_data():
    """Her test boş verilerle başlasın; testler birbirini etkilemesin."""
    students.clear()
    events.clear()
    reservations.clear()
    yield
    students.clear()
    events.clear()
    reservations.clear()
