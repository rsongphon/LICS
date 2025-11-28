#!/usr/bin/env python3
"""
Test script for Phase 8: Export Endpoint
Tests ZIP file generation for both JavaScript and Python targets
"""

import pytest
import zipfile
from io import BytesIO
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.main import app
from app.models import User, Experiment
from app.core.config import settings


def test_export_javascript_success(client: TestClient, db: Session, test_user: User):
    """Test successful JavaScript export"""
    # Create test experiment with compiled code
    experiment = Experiment(
        name="Test Export Experiment",
        description="Test description",
        created_by=test_user.id,
        psyexp_data={
            "react_flow": {
                "nodes": [
                    {
                        "id": "text1",
                        "type": "textstim",
                        "data": {"label": "text1"},
                    }
                ],
                "edges": [],
            },
            "component_props": {
                "text1": {
                    "text": "Hello World",
                    "font": "Arial",
                    "pos": [0, 0],
                }
            },
        },
        psychojs_code="""<!DOCTYPE html>
<html>
<head>
    <title>Test Experiment</title>
</head>
<body>
    <script>console.log('Test experiment');</script>
</body>
</html>""",
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]

    # Export experiment
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=javascript",
        headers={"Authorization": f"Bearer {token}"},
    )

    # Verify response
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/zip"
    assert "attachment" in response.headers["content-disposition"]
    assert "Test_Export_Experiment_javascript.zip" in response.headers["content-disposition"]

    # Verify ZIP contents
    zip_buffer = BytesIO(response.content)
    with zipfile.ZipFile(zip_buffer, 'r') as zip_file:
        # Check file list
        file_list = zip_file.namelist()
        assert "Test Export Experiment.html" in file_list
        assert "README.md" in file_list
        assert "resources/.gitkeep" in file_list

        # Verify HTML content
        html_content = zip_file.read("Test Export Experiment.html").decode('utf-8')
        assert "Test Experiment" in html_content
        assert "Test experiment" in html_content

        # Verify README content
        readme_content = zip_file.read("README.md").decode('utf-8')
        assert "Test Export Experiment" in readme_content
        assert "PsychoJS Experiment Export" in readme_content
        assert "Test description" in readme_content
        assert "Browser Requirements" in readme_content
        assert str(experiment.id) in readme_content


def test_export_python_success(client: TestClient, db: Session, test_user: User):
    """Test successful Python export"""
    # Create test experiment with compiled Python code
    experiment = Experiment(
        name="Python Test",
        description="Python export test",
        created_by=test_user.id,
        psyexp_data={
            "react_flow": {"nodes": [], "edges": []},
            "component_props": {},
        },
        python_code="""#!/usr/bin/env python
# -*- coding: utf-8 -*-
from psychopy import visual, core, event

win = visual.Window(size=(1024, 768), fullscr=False, units='height')

# Experiment code here
core.quit()
""",
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    assert response.status_code == 200
    token = response.json()["access_token"]

    # Export experiment
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=python",
        headers={"Authorization": f"Bearer {token}"},
    )

    # Verify response
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/zip"
    assert "Python_Test_python.zip" in response.headers["content-disposition"]

    # Verify ZIP contents
    zip_buffer = BytesIO(response.content)
    with zipfile.ZipFile(zip_buffer, 'r') as zip_file:
        # Check file list
        file_list = zip_file.namelist()
        assert "Python Test.py" in file_list
        assert "requirements.txt" in file_list
        assert "README.md" in file_list
        assert "data/.gitkeep" in file_list

        # Verify Python code
        python_content = zip_file.read("Python Test.py").decode('utf-8')
        assert "from psychopy import visual, core, event" in python_content
        assert "core.quit()" in python_content

        # Verify requirements.txt
        requirements = zip_file.read("requirements.txt").decode('utf-8')
        assert "psychopy" in requirements
        assert "numpy" in requirements

        # Verify README
        readme_content = zip_file.read("README.md").decode('utf-8')
        assert "Python Test" in readme_content
        assert "PsychoPy Experiment Export" in readme_content
        assert "Python export test" in readme_content


def test_export_not_compiled_javascript(client: TestClient, db: Session, test_user: User):
    """Test export fails when JavaScript not compiled"""
    experiment = Experiment(
        name="Not Compiled",
        created_by=test_user.id,
        psyexp_data={},
        psychojs_code=None,  # Not compiled
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    token = response.json()["access_token"]

    # Try to export
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=javascript",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 400
    assert "not compiled to JavaScript" in response.json()["detail"]


def test_export_not_compiled_python(client: TestClient, db: Session, test_user: User):
    """Test export fails when Python not compiled"""
    experiment = Experiment(
        name="Not Compiled Python",
        created_by=test_user.id,
        psyexp_data={},
        python_code=None,  # Not compiled
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    token = response.json()["access_token"]

    # Try to export
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=python",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 400
    assert "not compiled to Python" in response.json()["detail"]


def test_export_invalid_target(client: TestClient, db: Session, test_user: User):
    """Test export fails with invalid target"""
    experiment = Experiment(
        name="Test",
        created_by=test_user.id,
        psyexp_data={},
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    token = response.json()["access_token"]

    # Try to export with invalid target
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=invalid",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 400
    assert "Invalid target" in response.json()["detail"]


def test_export_not_found(client: TestClient, test_user: User):
    """Test export fails for non-existent experiment"""
    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    token = response.json()["access_token"]

    # Try to export non-existent experiment
    response = client.get(
        "/api/v1/experiments/00000000-0000-0000-0000-000000000000/export?target=javascript",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_export_unauthorized(client: TestClient, db: Session, test_user: User):
    """Test export requires authentication"""
    experiment = Experiment(
        name="Test",
        created_by=test_user.id,
        psyexp_data={},
        psychojs_code="<html></html>",
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Try to export without authentication
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=javascript"
    )

    assert response.status_code == 401


def test_export_special_characters_in_name(client: TestClient, db: Session, test_user: User):
    """Test export handles special characters in experiment name"""
    experiment = Experiment(
        name="Test / Experiment : Special * Chars?",
        created_by=test_user.id,
        psyexp_data={},
        psychojs_code="<html></html>",
    )
    db.add(experiment)
    db.commit()
    db.refresh(experiment)

    # Get auth token
    login_data = {
        "username": test_user.email,
        "password": "password123",
    }
    response = client.post("/api/v1/login/access-token", data=login_data)
    token = response.json()["access_token"]

    # Export experiment
    response = client.get(
        f"/api/v1/experiments/{experiment.id}/export?target=javascript",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    # Check that special characters are sanitized in filename
    content_disposition = response.headers["content-disposition"]
    assert "/" not in content_disposition.split("filename=")[1]
    assert ":" not in content_disposition.split("filename=")[1]
    assert "*" not in content_disposition.split("filename=")[1]
    assert "?" not in content_disposition.split("filename=")[1]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
