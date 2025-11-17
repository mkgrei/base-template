# Claude Meta-Layer Documentation

This directory contains the "brain" of the self-evolving project template - instructions, skills, and historical data that help AI assistants work more effectively with your codebase.

## Directory Structure

```
.claude/
├── README.md              # This file
├── instructions.md        # Development guidelines (READ THIS FIRST!)
├── skills/               # Reusable procedures
│   ├── log-interaction.md
│   ├── review-iteration.md
│   └── evolve-instructions.md
├── interactions/         # Logged development sessions (not in git)
├── reviews/             # Periodic analysis reports (not in git)
└── evolution/           # History of instruction changes (in git)
```

## Files Explained

### `instructions.md` 📘
**The most important file.** Contains:
- Core development principles
- Testing and quality requirements
- Project-specific patterns and conventions
- Common pitfalls and how to avoid them
- Self-evolution notes

**When to read**: Start of every development session
**When to update**: When patterns emerge or practices change

### `skills/*.md` 🛠️
Reusable procedures for common tasks. Each skill is a step-by-step guide for:
- **log-interaction.md**: Recording development sessions
- **review-iteration.md**: Analyzing patterns from logged interactions
- **evolve-instructions.md**: Updating guidelines based on insights

**When to use**: Follow the guidance in each skill file

### `interactions/` 💾
JSON logs of development sessions. Each session creates a subdirectory:
```
interactions/
└── 20251117-feature-name/
    ├── 120000.json  # First interaction
    ├── 130000.json  # Second interaction
    └── ...
```

**Storage**: Local only (gitignored)
**Purpose**: Data for analysis and pattern recognition

### `reviews/` 📊
Periodic analysis reports examining patterns across multiple sessions:
- What's working well
- What's causing problems
- Recommendations for improvement
- Metrics and trends

**Storage**: Local only (gitignored)
**Frequency**: Weekly or after major milestones

### `evolution/` 📈
Historical record of how `instructions.md` has evolved:
- What changed
- Why it changed
- Evidence supporting the change
- Expected impact

**Storage**: Committed to git
**Purpose**: Track the template's adaptation to your project

## The Self-Evolution Cycle

```
1. DEVELOP
   ↓
2. LOG (use log-interaction skill)
   ↓
3. ACCUMULATE DATA
   ↓
4. REVIEW (use review-iteration skill)
   ↓
5. EVOLVE (use evolve-instructions skill)
   ↓
   Back to 1. DEVELOP (with improved guidelines)
```

## Quick Start Guide

### For AI Assistants (Claude Code)

1. **At session start**: Read `instructions.md`
2. **During development**: Follow the guidelines
3. **After completing tasks**: Log using `log-interaction` skill
4. **Periodically**: Review and evolve using respective skills

### For Human Developers

1. **Setup**: Read `instructions.md` to understand project practices
2. **Daily work**: Let Claude follow the guidelines
3. **Weekly**: Review the `reviews/` to see patterns
4. **As needed**: Manually update `instructions.md` for major changes

## Best Practices

### DO ✅
- Read `instructions.md` before starting work
- Log significant interactions (not every tiny change)
- Review periodically to identify patterns
- Update instructions based on evidence
- Keep evolution logs clear and specific

### DON'T ❌
- Skip reading instructions
- Log trivial interactions
- Update instructions based on single occurrences
- Remove useful information without reason
- Let instructions become stale

## Example Workflow

```bash
# 1. Claude reads instructions
cat .claude/instructions.md

# 2. Development happens...

# 3. Log the interaction
python -c "from src.interaction_logger import log_interaction; \
log_interaction('20251117-task', 'Prompt', outcome='Done', success=True)"

# 4. Later, review patterns
# (Use review-iteration skill)

# 5. Update instructions if patterns emerge
# (Use evolve-instructions skill)
```

## Metrics to Track

The self-evolution system can track:
- **Success rate**: Percentage of tasks completed successfully
- **Common issues**: Frequently encountered problems
- **Effective patterns**: Approaches that work well
- **Development velocity**: Time to complete similar tasks
- **Code quality**: Test coverage, lint errors, etc.

## Evolution Philosophy

> "The map is not the territory, but a good map helps you navigate."

This meta-layer is a map of your project's development practices. Like any map:
- It should be **accurate** (based on real experience)
- It should be **current** (updated as territory changes)
- It should be **useful** (actionable guidance, not theory)
- It should be **concise** (include what matters, exclude what doesn't)

The best instructions emerge from actual development, not speculation. Start generic, evolve specific.

## Questions?

- How do I use skills? Follow the step-by-step instructions in each skill file
- When should I log? After completing significant tasks or learning something valuable
- How often should I review? Weekly, or after major milestones
- Can I modify this structure? Yes! Adapt it to your needs and document changes

---

**Remember**: This system is a tool, not a burden. Use it to make development better, not more complex.
