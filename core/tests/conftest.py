"""Test fixtures: an isolated store per test, the owned fixture estate on an
ephemeral port, and the standard demo engagement (scope sealed, ready to run)."""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from harch_core.domain.engagement import Engagement, fixture_lab_scope
from harch_core.fixtures.meridian_local import FixtureEstate
from harch_core.storage.db import connect
from harch_core.storage.repositories import EngagementRepository, now, new_engagement_id


@pytest.fixture()
def db():
    path = tempfile.mktemp(suffix=".db", prefix="harch-test-")
    conn = connect(path)
    yield conn
    conn.close()
    for suffix in ("", "-wal", "-shm"):
        try:
            import os

            os.remove(path + suffix)
        except FileNotFoundError:
            pass


@pytest.fixture()
def estate():
    fixture = FixtureEstate(port=0).start()
    yield fixture
    fixture.stop()


@pytest.fixture()
def engaged(db, estate):
    """One authorized engagement against the owned fixture estate."""
    engagements = EngagementRepository(db)
    engagement = Engagement(
        id=new_engagement_id(db), customer="HarchCorp Labs (self)", created_at=now()
    )
    engagements.create(engagement)
    contract = fixture_lab_scope(engagement.id, "meridian.local", estate.port)
    engagements.authorize_scope(engagement.id, contract)
    return {
        "conn": db,
        "engagement_id": engagement.id,
        "port": estate.port,
        "estate": estate,
    }
