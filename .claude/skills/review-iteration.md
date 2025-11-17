# Review Iteration Skill

This skill analyzes logged interactions to identify patterns, insights, and areas for improvement.

## When to Use
- After completing a major feature or milestone
- Weekly or at regular intervals
- When you notice recurring issues or patterns
- Before making significant architectural decisions

## How to Use

Follow these steps:

1. **Load Recent Interactions**: Read the interaction logs from `.claude/interactions/`
   ```python
   from src.interaction_logger import InteractionLogger

   logger = InteractionLogger()
   sessions = logger.get_all_sessions()

   # Get recent sessions (e.g., last N sessions or sessions from last week)
   for session_id in sessions[-5:]:  # Last 5 sessions
       interactions = logger.get_session_interactions(session_id)
       # Analyze interactions
   ```

2. **Analyze Patterns**: Look for:
   - **Recurring challenges**: Problems that appear multiple times
   - **Successful approaches**: Patterns that consistently work well
   - **Time sinks**: Tasks that take longer than expected
   - **Common mistakes**: Errors that keep happening
   - **Effective tools/libraries**: What's working well
   - **Documentation gaps**: Areas where instructions are unclear

3. **Generate Insights Report**: Create a structured analysis:
   ```markdown
   # Development Iteration Review
   Date: YYYY-MM-DD
   Sessions Analyzed: [list of session IDs]

   ## Successful Patterns
   - [Pattern 1]: Why it worked well
   - [Pattern 2]: Examples of usage

   ## Recurring Challenges
   - [Challenge 1]: How often it occurred, potential solutions
   - [Challenge 2]: Root causes

   ## Recommendations
   1. [Specific actionable recommendation]
   2. [Another recommendation]

   ## Metrics
   - Success rate: X%
   - Most modified files: [list]
   - Average task completion: [time/steps]
   ```

4. **Save Report**: Save the review to `.claude/reviews/YYYYMMDD-review.md`

5. **Update Instructions**: If patterns emerge, suggest updates to `.claude/instructions.md`

## Example Analysis

```python
from pathlib import Path
from src.interaction_logger import InteractionLogger
from collections import Counter

logger = InteractionLogger()
sessions = logger.get_all_sessions()

# Analyze last 10 sessions
all_interactions = []
for session_id in sessions[-10:]:
    all_interactions.extend(logger.get_session_interactions(session_id))

# Calculate metrics
success_rate = sum(1 for i in all_interactions if i.success) / len(all_interactions)
file_counter = Counter()
for interaction in all_interactions:
    file_counter.update(interaction.files_modified)

# Most frequently modified files
most_modified = file_counter.most_common(5)

# Common challenges (from notes/context)
challenges = [i.notes for i in all_interactions if not i.success]

print(f"Success Rate: {success_rate:.1%}")
print(f"Most Modified Files: {most_modified}")
print(f"Common Challenges: {challenges}")
```

## What to Look For

### Green Flags (Keep Doing)
- High success rate on first try
- Clear, well-documented code
- Good test coverage
- Fast iteration cycles

### Yellow Flags (Investigate)
- Repeatedly modifying the same files
- Tests failing frequently
- Unclear requirements
- Long debugging sessions

### Red Flags (Needs Attention)
- Low success rate (<70%)
- Frequent rollbacks
- Repeated similar bugs
- Missing documentation causing confusion

## Outputs

The review should produce:
1. A markdown report in `.claude/reviews/`
2. Suggested updates to `.claude/instructions.md`
3. New skills if recurring patterns emerge
4. Recommendations for the developer
