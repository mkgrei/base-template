"""Interaction logging system for recording LLM development sessions."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from pydantic import Field

from src.models.base import BaseModel


class Interaction(BaseModel):
    """Model for a single interaction between developer and LLM."""

    timestamp: datetime = Field(
        default_factory=datetime.now, description="When interaction occurred"
    )
    session_id: str = Field(..., description="Unique session identifier")
    prompt: str = Field(..., description="Developer's prompt/request")
    context: dict[str, Any] = Field(
        default_factory=dict, description="Additional context"
    )
    outcome: str | None = Field(None, description="Outcome of the interaction")
    files_modified: list[str] = Field(
        default_factory=list, description="Files modified"
    )
    success: bool = Field(True, description="Whether interaction was successful")
    notes: str = Field("", description="Additional notes or observations")


class InteractionLogger:
    """Logger for recording development interactions."""

    def __init__(self, log_dir: Path | None = None):
        """Initialize the interaction logger.

        Args:
            log_dir: Directory to store interaction logs (defaults to .claude/interactions)
        """
        if log_dir is None:
            log_dir = Path.cwd() / ".claude" / "interactions"
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)

    def log_interaction(self, interaction: Interaction) -> Path:
        """Log an interaction to a JSON file.

        Args:
            interaction: The interaction to log

        Returns:
            Path to the created log file
        """
        # Create session directory
        session_dir = self.log_dir / interaction.session_id
        session_dir.mkdir(exist_ok=True)

        # Create timestamped filename with microseconds for uniqueness
        timestamp = interaction.timestamp.strftime("%Y%m%d_%H%M%S_%f")
        log_file = session_dir / f"{timestamp}.json"

        # Write interaction to file
        with open(log_file, "w") as f:
            json.dump(
                interaction.model_dump(mode="json"),
                f,
                indent=2,
                default=str,
            )

        return log_file

    def get_session_interactions(self, session_id: str) -> list[Interaction]:
        """Retrieve all interactions for a session.

        Args:
            session_id: Session identifier

        Returns:
            List of interactions for the session
        """
        session_dir = self.log_dir / session_id
        if not session_dir.exists():
            return []

        interactions = []
        for log_file in sorted(session_dir.glob("*.json")):
            with open(log_file) as f:
                data = json.load(f)
                interactions.append(Interaction(**data))

        return interactions

    def get_all_sessions(self) -> list[str]:
        """Get list of all session IDs.

        Returns:
            List of session IDs
        """
        return [d.name for d in self.log_dir.iterdir() if d.is_dir()]


# Convenience function for quick logging
def log_interaction(
    session_id: str,
    prompt: str,
    outcome: str | None = None,
    files_modified: list[str] | None = None,
    success: bool = True,
    notes: str = "",
    **context: Any,
) -> Path:
    """Quick function to log an interaction.

    Args:
        session_id: Unique session identifier
        prompt: Developer's prompt/request
        outcome: Outcome of the interaction
        files_modified: List of files modified
        success: Whether interaction was successful
        notes: Additional notes
        **context: Additional context as keyword arguments

    Returns:
        Path to the created log file
    """
    logger = InteractionLogger()
    interaction = Interaction(
        session_id=session_id,
        prompt=prompt,
        outcome=outcome or "",
        files_modified=files_modified or [],
        success=success,
        notes=notes,
        context=context,
    )
    return logger.log_interaction(interaction)
