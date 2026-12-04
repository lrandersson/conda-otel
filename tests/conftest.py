from __future__ import annotations

import pytest
from opentelemetry.sdk._logs.export import InMemoryLogRecordExporter

from conda_otel.core import Provider
from conda_otel.events import SUPPORTED_COMMAND_OUTCOME_PAIRS, EventSelector


@pytest.fixture
def in_memory() -> Provider:
    """Provider that keeps its records in memory and subscribes to every event.

    Note: tests that assert event filtering need their own explicit selectors.
    """
    return Provider(
        "in-memory",
        InMemoryLogRecordExporter(),
        events=[
            EventSelector.exact(command, outcome)
            for command, outcome in SUPPORTED_COMMAND_OUTCOME_PAIRS
        ],
    )
