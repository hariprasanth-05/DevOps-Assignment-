import os
import tempfile

# Use a temporary folder so the test starts with zero visits
os.environ["DATA_DIR"] = tempfile.mkdtemp()

from app import app

def test_home_page():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"Visits: 1" in response.data
