# LLM Project Template

A self-evolving template for AI-assisted development with Claude Code. This template provides not just a project scaffold, but a **meta-layer** of instructions and tools that help AI assistants work more effectively with your codebase and **learn from each development iteration**.

## 🌟 What Makes This Special?

Unlike traditional project templates, this repository includes:

1. **LLM-Optimized Instructions** - Clear guidelines in `.claude/instructions.md` that help AI assistants understand your project's patterns and practices
2. **Interaction Logging** - Automatic recording of development sessions for analysis and learning
3. **Self-Evolution System** - Skills that review past work and update instructions based on what works
4. **Quality Enforcement** - Automated linting, formatting, and testing to maintain code quality
5. **Complete DevOps Setup** - Docker, GitHub Actions, and Makefile for seamless development

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer
- Docker (optional, for containerized deployment)

### Installation

```bash
# Clone the template
git clone <your-repo-url>
cd llm-project-template

# Install dependencies
make install-dev

# Verify setup
make check
```

## 📁 Project Structure

```
.
├── .claude/                    # LLM meta-layer (the magic happens here!)
│   ├── instructions.md         # Development guidelines for AI assistants
│   ├── skills/                 # Reusable skills for common tasks
│   │   ├── log-interaction.md  # Log development sessions
│   │   ├── review-iteration.md # Analyze patterns and insights
│   │   └── evolve-instructions.md # Update guidelines based on learning
│   ├── interactions/           # Logged development sessions
│   ├── reviews/               # Periodic iteration reviews
│   └── evolution/             # History of instruction changes
├── src/                       # Source code
│   ├── models/               # Pydantic models
│   └── interaction_logger.py # Interaction logging system
├── tests/                    # Test suite
├── .github/workflows/        # CI/CD pipelines
├── Dockerfile               # Container definition
├── Makefile                # Development commands
└── pyproject.toml          # Project configuration
```

## 🛠️ Development Workflow

### Daily Development

```bash
# Run tests
make test

# Lint code
make lint

# Format code
make format

# All checks (format + lint + test)
make check
```

### Using Claude Skills

When working with Claude Code, you can use special skills:

1. **After completing a task**: Use the `/log-interaction` skill to record what was done
2. **Weekly or after milestones**: Use `/review-iteration` to analyze patterns
3. **When patterns emerge**: Use `/evolve-instructions` to update guidelines

### Docker

```bash
# Build image
make docker-build

# Run container
make docker-run
```

## 🧠 The Self-Evolution System

This template's superpower is its ability to **learn and adapt** to your project:

### How It Works

```mermaid
graph LR
    A[Development] --> B[Log Interaction]
    B --> C[Accumulate Data]
    C --> D[Review Patterns]
    D --> E[Update Instructions]
    E --> A
```

1. **Development**: You (or Claude) work on tasks
2. **Log Interaction**: Each significant task is logged with context
3. **Accumulate Data**: Logs build up over time
4. **Review Patterns**: Periodically analyze what works and what doesn't
5. **Update Instructions**: Improve guidelines based on evidence
6. **Better Development**: Next iteration is more informed

### Example Evolution

**Week 1**: Generic Python best practices
**Week 2**: Notice Pydantic validators used frequently → Add to successful patterns
**Week 3**: Encounter timezone bugs twice → Add warning to instructions
**Week 4**: Discover optimal file structure → Document as convention
**Result**: Instructions become increasingly tailored to YOUR project

## 📝 Key Files Explained

### `.claude/instructions.md`
The living document that guides AI-assisted development. Contains:
- Development principles
- Testing requirements
- Code quality standards
- Project-specific patterns
- Common pitfalls
- Self-evolution notes (updated over time)

### `src/interaction_logger.py`
Python module for recording development sessions:

```python
from src.interaction_logger import log_interaction

log_interaction(
    session_id="20251117-add-feature",
    prompt="Add user authentication",
    outcome="Implemented JWT-based auth",
    files_modified=["src/auth.py", "tests/test_auth.py"],
    success=True,
    notes="Pydantic validation worked great for tokens"
)
```

### Skills in `.claude/skills/`
Reusable procedures for common tasks:
- `log-interaction.md` - Record development sessions
- `review-iteration.md` - Analyze patterns from logs
- `evolve-instructions.md` - Update guidelines based on insights

## 🎯 Best Practices

### When Working with Claude Code

1. **Read `.claude/instructions.md`** at the start of each session
2. **Log significant interactions** after completing tasks
3. **Review periodically** (weekly or after major milestones)
4. **Let the system evolve** - update instructions as patterns emerge
5. **Enforce quality** - Always run `make check` before committing

### Code Quality Requirements

- ✅ All tests must pass
- ✅ Code must be linted (ruff)
- ✅ Code must be formatted (ruff)
- ✅ Type hints on all functions
- ✅ Docstrings on public APIs
- ✅ >80% test coverage target

## 🔧 Configuration

### Python Dependencies
Managed via `pyproject.toml` and installed with `uv`:
- **Core**: pydantic, pydantic-settings
- **Dev**: pytest, ruff, pytest-cov

### Linting & Formatting
Configured via `pyproject.toml`:
- Line length: 100
- Target: Python 3.11+
- Includes: pycodestyle, pyflakes, isort, flake8-bugbear, etc.

### Testing
Pytest configuration in `pyproject.toml`:
- Auto-discover tests in `tests/`
- Coverage reporting (terminal + HTML)
- Strict mode enabled

## 🚢 CI/CD

### GitHub Actions

**Tests** (`.github/workflows/test.yml`):
- Triggers on push to main/develop for relevant file changes
- Tests on Python 3.11 and 3.12
- Runs linting, formatting checks, and tests
- Uploads coverage to Codecov

**Build** (`.github/workflows/build.yml`):
- Triggers on push to main and on tags
- Builds Docker image
- Publishes to GitHub Container Registry
- Only runs for significant events (not every PR)

## 📊 Project Evolution Tracking

The template tracks its own evolution:

```
.claude/evolution/
├── 20251117-initial.md      # Initial setup
├── 20251124-add-patterns.md # Added successful patterns
└── 20251201-timezone-fix.md # Added timezone handling guide
```

Each file documents:
- What changed in instructions
- Why it changed
- Evidence supporting the change
- Expected impact

## 🤝 Contributing

When adding features to this template:

1. Follow the existing patterns
2. Add tests for new functionality
3. Update `.claude/instructions.md` if needed
4. Run `make check` before committing
5. Document significant changes

## 📄 License

[Choose your license]

## 🙏 Acknowledgments

This template is designed for use with:
- [Claude Code](https://docs.anthropic.com/claude-code) - AI-assisted development
- [uv](https://github.com/astral-sh/uv) - Fast Python package manager
- [ruff](https://github.com/astral-sh/ruff) - Fast Python linter/formatter
- [pytest](https://pytest.org) - Testing framework
- [Pydantic](https://pydantic.dev) - Data validation

---

**Start building something amazing with AI assistance that gets better over time!** 🚀
