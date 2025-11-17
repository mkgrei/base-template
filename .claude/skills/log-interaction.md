# Log Interaction Skill

This skill helps you log the current development interaction for future analysis and learning.

## When to Use
- After completing a significant development task
- When encountering and solving a tricky problem
- When discovering a useful pattern or approach
- At the end of a development session

## How to Use

Follow these steps:

1. **Gather Context**: Collect information about what was done:
   - What was the original request/prompt?
   - What files were modified?
   - Was the task successful?
   - What challenges were encountered?
   - What patterns or insights emerged?

2. **Generate Session ID**: Create a session ID based on the current date and a brief task description:
   - Format: `YYYYMMDD-brief-description`
   - Example: `20251117-add-user-auth`

3. **Log the Interaction**: Use Python to log the interaction:
   ```python
   from src.interaction_logger import log_interaction

   log_interaction(
       session_id="YYYYMMDD-task-description",
       prompt="Original developer request",
       outcome="What was accomplished",
       files_modified=["list", "of", "modified", "files"],
       success=True,  # or False
       notes="Any important observations or lessons learned",
       # Additional context
       challenges="What was difficult",
       solutions="How challenges were solved",
       patterns_used="What patterns or approaches worked well"
   )
   ```

4. **Confirm**: Let the developer know the interaction was logged and where to find it.

## Example

```python
from src.interaction_logger import log_interaction

log_interaction(
    session_id="20251117-pydantic-validation",
    prompt="Add input validation to user registration",
    outcome="Implemented Pydantic models for user data validation",
    files_modified=[
        "src/models/user.py",
        "src/api/auth.py",
        "tests/test_user_validation.py"
    ],
    success=True,
    notes="Pydantic's validation is very effective. Consider using it for all data inputs.",
    challenges="Complex nested validation logic",
    solutions="Used Pydantic validators and field_validator decorator",
    patterns_used="Pydantic BaseModel with custom validators"
)
```

## Notes
- Be specific and detailed in your logging
- Focus on insights that will be useful for future development
- Log both successes and failures - failures teach important lessons
