"""Tests for heat map front-end table endpoints."""

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Generator
from unittest import mock

import pytest
import sqlalchemy
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool

from ..database import Base, InstTable, JobTable, ModelTable, get_session
from ..main import app
from ..test_helper import DATAKINDER, USER_UUID
from ..utilities import get_current_active_user, uuid_to_str

DATETIME_TESTING = datetime.today()
INST_UUID = uuid.UUID("1d7c75c3-3eda-4294-9c66-75ea8af97b55")
MODEL_UUID = uuid.UUID("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee")
JOB_RUN_ID = 4242


@pytest.fixture(name="session")
def session_fixture():
    engine = sqlalchemy.create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    try:
        with sqlalchemy.orm.Session(engine) as session:
            session.add(
                InstTable(
                    id=INST_UUID,
                    name="valid_school",
                    state="NY",
                    pdp_id="12345",
                    edvise_id=None,
                    legacy_id=None,
                    created_at=DATETIME_TESTING,
                    updated_at=DATETIME_TESTING,
                )
            )
            session.add(
                ModelTable(
                    id=MODEL_UUID,
                    inst_id=INST_UUID,
                    name="retention_model",
                    created_by=USER_UUID,
                    created_at=DATETIME_TESTING,
                    updated_at=DATETIME_TESTING,
                )
            )
            session.add(
                JobTable(
                    id=JOB_RUN_ID,
                    model_id=MODEL_UUID,
                    created_by=USER_UUID,
                    triggered_at=DATETIME_TESTING,
                    batch_name="spring_batch",
                    model_run_id="mlflow-run-abc",
                    output_valid=True,
                )
            )
            session.commit()
            yield session
    finally:
        Base.metadata.drop_all(engine)


@pytest.fixture(name="client")
def client_fixture(
    session: sqlalchemy.orm.Session,
) -> Generator[TestClient, None, None]:
    def get_session_override():
        return session

    def get_current_active_user_override():
        return DATAKINDER

    app.dependency_overrides[get_session] = get_session_override
    app.dependency_overrides[get_current_active_user] = get_current_active_user_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


def test_feature_heatmap_endpoint(client: TestClient) -> None:
    fake_df = object()
    with (
        mock.patch(
            "src.webapp.routers.front_end_tables._load_inference_output_for_run",
            return_value=fake_df,
        ),
        mock.patch(
            "src.webapp.routers.front_end_tables._compute_frequency_by_rank",
            return_value={
                "min_score": 0.0,
                "max_score": 1.0,
                "top_n": 10,
                "eligible_student_count": 2,
                "ranks": [1, 2],
                "rows": [{"indicator": "GPA", "total_count": 2}],
            },
        ) as mock_compute,
    ):
        response = client.get(
            f"/institutions/{uuid_to_str(INST_UUID)}/inference/feature-heatmap/{JOB_RUN_ID}"
        )

    assert response.status_code == 200
    body = response.json()
    assert body["job_run_id"] == str(JOB_RUN_ID)
    assert body["eligible_student_count"] == 2
    mock_compute.assert_called_once()


def test_feature_heatmap_summary_endpoint(client: TestClient) -> None:
    fake_df = object()
    with (
        mock.patch(
            "src.webapp.routers.front_end_tables._load_inference_output_for_run",
            return_value=fake_df,
        ),
        mock.patch(
            "src.webapp.routers.front_end_tables._compute_feature_summary",
            return_value={
                "min_score": 0.55,
                "max_score": 1.0,
                "top_n": 5,
                "eligible_student_count": 1,
                "rows": [{"indicator": "GPA", "n": 1}],
            },
        ) as mock_compute,
    ):
        response = client.get(
            f"/institutions/{uuid_to_str(INST_UUID)}/inference/feature-heatmap-summary/{JOB_RUN_ID}",
            params={"min_score": 0.55, "max_score": 1.0, "top_n": 5},
        )

    assert response.status_code == 200
    body = response.json()
    assert body["job_run_id"] == str(JOB_RUN_ID)
    assert body["top_n"] == 5
    mock_compute.assert_called_once()


def test_classification_threshold_endpoint(client: TestClient) -> None:
    with (
        mock.patch(
            "src.webapp.routers.front_end_tables._heatmap_workspace_client",
            return_value=mock.Mock(),
        ),
        mock.patch(
            "src.webapp.routers.front_end_tables._volume_catalog_name",
            return_value="dev_sst_02",
        ),
        mock.patch(
            "src.webapp.routers.front_end_tables._read_classification_threshold",
            return_value=0.6,
        ) as mock_threshold,
    ):
        response = client.get(
            f"/institutions/{uuid_to_str(INST_UUID)}/inference/classification-threshold/{JOB_RUN_ID}"
        )

    assert response.status_code == 200
    assert response.json() == {
        "job_run_id": str(JOB_RUN_ID),
        "model_run_id": "mlflow-run-abc",
        "classification_threshold": 0.6,
    }
    mock_threshold.assert_called_once()
