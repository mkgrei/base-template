# Evolve Instructions Skill

This skill updates the `.claude/instructions.md` file based on insights from iteration reviews and development experience.

## When to Use
- After completing a review-iteration analysis
- When discovering a valuable new pattern or practice
- When project-specific conventions emerge
- After resolving a recurring issue

## How to Use

Follow these steps:

1. **Identify What to Update**: Based on your analysis, determine which sections need updates:
   - New successful patterns to document
   - Common issues to warn about
   - Project-specific conventions that have emerged
   - Better workflows or practices discovered

2. **Read Current Instructions**: Always read `.claude/instructions.md` first to understand current content

3. **Prepare Updates**: Structure your updates clearly:
   - For **Successful Patterns**: Add to the appropriate section with examples
   - For **Common Issues**: Add warnings or best practices
   - For **Project Conventions**: Update the "Project-Specific Patterns" section
   - For **Workflow Improvements**: Update the "Development Workflow" section

4. **Update Instructions**: Make focused, specific updates:
   ```markdown
   ### Successful Patterns
   - **Pattern Name**: Clear description of the pattern
     - When to use: Specific scenarios
     - Example: Code or process example
     - Why it works: Explanation of benefits

   ### Common Issues Encountered
   - **Issue Name**: Description of the problem
     - Symptoms: How to recognize it
     - Solution: How to fix or avoid it
     - Prevention: Best practices to prevent it
   ```

5. **Update Metadata**: Update the "Last Updated" date and increment version

6. **Document the Change**: Log what was changed and why in `.claude/evolution/YYYYMMDD-changes.md`

## Example: Adding a Successful Pattern

```markdown
### Successful Patterns

#### Factory Pattern for Pydantic Models
- **When to use**: Creating complex models with many optional fields or variants
- **Example**:
  ```python
  class UserFactory:
      @staticmethod
      def create_user(role: str, **kwargs) -> User:
          if role == "admin":
              return AdminUser(**kwargs)
          elif role == "regular":
              return RegularUser(**kwargs)
          raise ValueError(f"Unknown role: {role}")
  ```
- **Why it works**: Keeps model creation logic centralized and testable
- **Added**: 2025-11-17 - After observing this pattern used successfully in 5+ sessions
```

## Example: Adding a Common Issue

```markdown
### Common Issues Encountered

#### Timezone Handling in Datetime Fields
- **Problem**: Inconsistent timezone handling causing comparison issues
- **Symptoms**: DateTime comparison tests failing intermittently
- **Solution**: Always use UTC for storage, convert to local time only for display
- **Prevention**:
  - Use `datetime.now(timezone.utc)` instead of `datetime.now()`
  - Add timezone validation in Pydantic models
  - Configure pytest to use UTC timezone
- **Added**: 2025-11-17 - Encountered in 3 separate sessions
```

## Guidelines for Updates

### DO:
- Be specific and actionable
- Include examples
- Explain the "why" behind recommendations
- Keep language clear and concise
- Update based on evidence (multiple occurrences)
- Version your changes

### DON'T:
- Add untested advice
- Make changes based on single occurrences
- Remove information without good reason
- Write vague guidelines
- Ignore existing structure

## Evolution Tracking

Create a log entry in `.claude/evolution/YYYYMMDD-changes.md`:

```markdown
# Evolution Log: YYYY-MM-DD

## Changes Made
1. **Added pattern**: Factory Pattern for Pydantic Models
   - Reason: Used successfully in 5+ sessions
   - Section: Successful Patterns

2. **Added warning**: Timezone Handling
   - Reason: Recurring issue across 3 sessions
   - Section: Common Issues Encountered

## Evidence
- Sessions: 20251115-user-auth, 20251116-api-endpoints, 20251117-data-export
- Success rate improved from 75% to 90% after applying patterns

## Impact
- Expected to reduce datetime-related bugs
- Should speed up model creation tasks
- Better consistency in code structure
```

## Self-Improvement Cycle

```
Development → Log Interactions → Review Patterns →
→ Evolve Instructions → Better Development → (repeat)
```

Each iteration should make the instructions more tailored to the specific project, creating a positive feedback loop of continuous improvement.
