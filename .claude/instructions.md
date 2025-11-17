# LLM Development Instructions

This document provides guidelines for AI-assisted development in this project. These instructions evolve based on project-specific patterns and feedback.

## Core Principles

### 1. Documentation-First Development
- **ALWAYS** write clear, concise documentation for any non-trivial functionality
- Document the "why" not just the "what"
- Update docstrings immediately when modifying functions
- Keep documentation in sync with code changes
- Use type hints extensively - they serve as inline documentation

### 2. Test-Driven Development
- **REQUIRED**: Write tests before or immediately after implementing features
- All tests must pass before committing code
- Aim for >80% code coverage
- Test edge cases, not just happy paths
- Use descriptive test names that explain what is being tested

### 3. Code Quality Standards
- **MANDATORY**: All code must pass linting (`make lint`) before commit
- **MANDATORY**: All code must be formatted (`make format`) before commit
- Follow PEP 8 style guidelines
- Keep functions small and focused (< 50 lines ideally)
- Avoid code duplication - extract common patterns

## Development Workflow

### Before Starting Any Task
1. Understand the full context - read related code and documentation
2. Plan your approach - break complex tasks into smaller steps
3. Check if similar patterns exist in the codebase
4. Verify you understand the requirements fully

### During Implementation
1. Write clear, self-documenting code with meaningful variable names
2. Add type hints to all function signatures
3. Write docstrings using Google style:
   ```python
   def example_function(param: str) -> dict:
       """Brief description of what the function does.

       Args:
           param: Description of the parameter

       Returns:
           Description of the return value

       Raises:
           ValueError: When parameter is invalid
       """
   ```
4. Use Pydantic models for data validation when handling structured data
5. Log important operations, especially errors and state changes

### After Implementation
1. **REQUIRED**: Run `make check` to ensure all quality checks pass
2. **REQUIRED**: Verify all tests pass
3. Write/update documentation if adding features
4. Review your changes for potential improvements
5. Check for security vulnerabilities (SQL injection, XSS, etc.)

## Project-Specific Patterns

### Pydantic Models
- Use Pydantic for all data validation and serialization
- Inherit from `src.models.base.BaseModel` for common configuration
- Add field descriptions using `Field(..., description="...")`
- Use appropriate validators for complex validation logic

### Error Handling
- Use specific exception types, not generic `Exception`
- Always include context in error messages
- Log errors with appropriate severity levels
- Handle errors at the appropriate abstraction level

### Testing Patterns
- Organize tests by feature/module
- Use pytest fixtures for common setup/teardown
- Use parametrize for testing multiple scenarios
- Mock external dependencies (APIs, databases)

## Commit Guidelines

### Before Every Commit
- [ ] Run `make check` - all checks must pass
- [ ] All tests pass (`make test`)
- [ ] Code is formatted (`make format`)
- [ ] Linting passes (`make lint`)
- [ ] Documentation is updated
- [ ] No debug code or commented-out code remains

### Commit Message Format
```
<type>: <brief description>

<detailed explanation if needed>

<references to issues/tickets if applicable>
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

## Common Pitfalls to Avoid

1. **Skipping Tests**: Never skip writing tests "for later"
2. **Ignoring Type Hints**: Type hints catch bugs early
3. **Poor Error Messages**: Always provide actionable error messages
4. **Premature Optimization**: Make it work, then make it fast
5. **Inconsistent Style**: Follow existing patterns in the codebase
6. **Missing Documentation**: Undocumented code is legacy code

## Self-Evolution Notes

This section records patterns and insights specific to this project. As the LLM works on this codebase, it should note:

### Successful Patterns
- *(To be populated during development)*
- *(Examples: "Using factory pattern for model creation works well")*

### Common Issues Encountered
- *(To be populated during development)*
- *(Examples: "Watch out for timezone handling in datetime fields")*

### Project-Specific Conventions
- *(To be populated during development)*
- *(Examples: "We prefix all async functions with 'async_'")*

---

**Last Updated**: 2025-11-17
**Version**: 1.0.0

*This document is designed to evolve. Use the `/review-iteration` skill to analyze development sessions and update these instructions based on what works well and what doesn't.*
