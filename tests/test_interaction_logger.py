"""Tests for interaction logging system."""


import pytest

from src.interaction_logger import Interaction, InteractionLogger


class TestInteractionLogger:
    """Tests for InteractionLogger."""

    @pytest.fixture
    def temp_log_dir(self, tmp_path):
        """Create a temporary log directory."""
        return tmp_path / "test_logs"

    @pytest.fixture
    def logger(self, temp_log_dir):
        """Create a logger with temporary directory."""
        return InteractionLogger(log_dir=temp_log_dir)

    def test_create_logger(self, temp_log_dir):
        """Test logger creation."""
        logger = InteractionLogger(log_dir=temp_log_dir)
        assert logger.log_dir == temp_log_dir
        assert logger.log_dir.exists()

    def test_log_interaction(self, logger):
        """Test logging an interaction."""
        interaction = Interaction(
            session_id="test-session",
            prompt="Create a new feature",
            outcome="Feature created successfully",
            files_modified=["src/main.py", "tests/test_main.py"],
            success=True,
            notes="Worked well",
        )

        log_file = logger.log_interaction(interaction)
        assert log_file.exists()
        assert log_file.parent.name == "test-session"

    def test_get_session_interactions(self, logger):
        """Test retrieving session interactions."""
        import time
        from datetime import datetime

        # Log multiple interactions with unique timestamps
        for i in range(3):
            interaction = Interaction(
                session_id="test-session",
                prompt=f"Task {i}",
                outcome=f"Completed task {i}",
                timestamp=datetime.now(),
            )
            logger.log_interaction(interaction)
            time.sleep(0.01)  # Ensure different timestamps

        interactions = logger.get_session_interactions("test-session")
        assert len(interactions) == 3
        assert all(i.session_id == "test-session" for i in interactions)

    def test_get_nonexistent_session(self, logger):
        """Test retrieving interactions for nonexistent session."""
        interactions = logger.get_session_interactions("nonexistent")
        assert interactions == []

    def test_get_all_sessions(self, logger):
        """Test retrieving all session IDs."""
        # Create interactions for multiple sessions
        for session_id in ["session-1", "session-2", "session-3"]:
            interaction = Interaction(session_id=session_id, prompt="Test")
            logger.log_interaction(interaction)

        sessions = logger.get_all_sessions()
        assert len(sessions) == 3
        assert set(sessions) == {"session-1", "session-2", "session-3"}
