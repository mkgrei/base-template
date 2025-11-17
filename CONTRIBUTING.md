# Contributing to This Project

Thank you for your interest in contributing! This project uses a self-evolving template with AI assistance. Here's how to work effectively within this system.

## Getting Started

### 1. Setup Your Environment

```bash
# Clone the repository
git clone <repo-url>
cd llm-project-template

# Install uv if you don't have it
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
make install-dev

# (Optional) Install pre-commit hooks
pip install pre-commit
pre-commit install

# Verify everything works
make check
```

### 2. Understand the Project Structure

**Read these first**:
1. `README.md` - Project overview and quick start
2. `.claude/instructions.md` - Development guidelines
3. `.claude/README.md` - Understanding the meta-layer

## Development Workflow

### For AI-Assisted Development (Recommended)

When using Claude Code or similar AI assistants:

```bash
# 1. Start by reading the instructions
cat .claude/instructions.md

# 2. Work on your task following the guidelines

# 3. Before committing, ensure quality
make check

# 4. Log significant work (helps the project evolve)
# See .claude/skills/log-interaction.md for details
```

### For Traditional Development

```bash
# 1. Create a feature branch
git checkout -b feature/your-feature-name

# 2. Make your changes
# Follow the guidelines in .claude/instructions.md

# 3. Add tests
# All new code should have tests

# 4. Run quality checks
make format  # Format code
make lint    # Check linting
make test    # Run tests
make check   # All of the above

# 5. Commit and push
git commit -m "feat: your feature description"
git push origin feature/your-feature-name

# 6. Create a pull request
```

## Code Quality Requirements

All contributions must meet these standards:

### ✅ Required Checks
- [ ] All tests pass (`make test`)
- [ ] Code is formatted (`make format`)
- [ ] Linting passes (`make lint`)
- [ ] Type hints on all functions
- [ ] Docstrings on public APIs
- [ ] Test coverage >80% for new code

### 📝 Documentation
- [ ] Update docstrings for changed functions
- [ ] Update README if adding features
- [ ] Update `.claude/instructions.md` if establishing patterns
- [ ] Add comments for complex logic

### 🧪 Testing
- [ ] Write tests before or with your code
- [ ] Test happy paths and edge cases
- [ ] Use descriptive test names
- [ ] Keep tests focused and independent

## Commit Message Format

We follow conventional commits:

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples**:
```
feat(auth): add JWT authentication
fix(api): handle null values in response
docs(readme): update installation instructions
test(models): add validation tests for User model
```

## Working with the Self-Evolution System

This project has a unique self-evolution feature. You can contribute to making it better:

### As a Developer

1. **Follow the guidelines** in `.claude/instructions.md`
2. **Update instructions** when you discover better patterns
3. **Log important learnings** (see `.claude/skills/log-interaction.md`)
4. **Review periodically** (see `.claude/skills/review-iteration.md`)

### When to Update Instructions

Update `.claude/instructions.md` when:
- You discover a pattern used consistently (3+ times)
- You solve a recurring problem
- You establish a project-specific convention
- You find a pitfall worth warning about

**How to update**:
1. Read `.claude/skills/evolve-instructions.md`
2. Make your changes to `.claude/instructions.md`
3. Document in `.claude/evolution/YYYYMMDD-description.md`
4. Submit as part of your PR

## Code Style Guide

### Python Style
- Follow PEP 8 (enforced by ruff)
- Line length: 100 characters
- Use type hints everywhere
- Prefer explicit over implicit
- Use meaningful variable names

### Pydantic Models
```python
from pydantic import Field
from src.models.base import BaseModel

class MyModel(BaseModel):
    """Brief description of the model."""

    field_name: str = Field(
        ...,
        min_length=1,
        description="What this field represents"
    )
```

### Functions
```python
def my_function(param: str, option: bool = False) -> dict[str, Any]:
    """Brief description of what the function does.

    Args:
        param: Description of param
        option: Description of option

    Returns:
        Description of return value

    Raises:
        ValueError: When something goes wrong
    """
    # Implementation
```

### Tests
```python
class TestMyFeature:
    """Tests for my feature."""

    def test_specific_behavior(self):
        """Test that specific behavior works correctly."""
        # Arrange
        input_data = "test"

        # Act
        result = my_function(input_data)

        # Assert
        assert result["status"] == "success"
```

## Common Tasks

### Running Tests
```bash
# Run all tests
make test

# Run specific test file
pytest tests/test_models.py

# Run specific test
pytest tests/test_models.py::TestExampleModel::test_create_valid_model

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=src --cov-report=html
```

### Docker
```bash
# Build image
make docker-build

# Run container
make docker-run

# Build and run
make docker-build && make docker-run
```

### Linting and Formatting
```bash
# Format code (modifies files)
make format

# Check linting (read-only)
make lint

# Fix auto-fixable lint issues
ruff check --fix src tests
```

## Troubleshooting

### Tests Failing
```bash
# Get detailed output
pytest -vv

# Run only failed tests
pytest --lf

# Debug a specific test
pytest -vv --pdb tests/test_file.py::test_name
```

### Linting Errors
```bash
# See what's wrong
make lint

# Auto-fix what's possible
ruff check --fix src tests

# Format code
make format
```

### Import Errors
```bash
# Ensure you're in the project root
cd /path/to/project

# Ensure dependencies are installed
make install-dev

# Check Python path
python -c "import sys; print('\n'.join(sys.path))"
```

## Getting Help

- **Documentation Issues**: Check README.md and .claude/instructions.md
- **Code Questions**: Read the existing code and tests for examples
- **Process Questions**: See .claude/README.md for meta-layer details
- **Bugs**: Open an issue with reproduction steps
- **Ideas**: Open an issue for discussion before implementing

## Pull Request Process

1. **Create a branch** from `main` or `develop`
2. **Make your changes** following the guidelines
3. **Ensure quality** with `make check`
4. **Update documentation** if needed
5. **Write clear commit messages**
6. **Open a PR** with:
   - Clear description of changes
   - Link to related issues
   - Screenshots if UI changes
   - Notes on testing done

7. **Address review feedback**
8. **Ensure CI passes**
9. **Squash commits** if requested
10. **Wait for approval and merge**

## Recognition

Contributors are recognized in:
- Git commit history
- Release notes
- Project contributors list

Significant contributors may be added to project maintainers.

## Code of Conduct

- Be respectful and constructive
- Welcome newcomers
- Focus on what's best for the project
- Show empathy towards other contributors
- Accept constructive criticism gracefully

## Questions?

If you're unsure about anything:
1. Check existing documentation
2. Look at similar code in the project
3. Ask in an issue or discussion
4. Reach out to maintainers

---

**Thank you for contributing!** Your work helps make this project better for everyone.
