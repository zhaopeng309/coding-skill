# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

Coding Skill is a plan-driven development toolkit that enforces a structured workflow for software projects. It ensures each project undergoes detailed planning, review, implementation, and testing. The core principle is "plan first, execute later".

## Key Principles (Mandatory Prerequisites)

1. **Virtual Environment Isolation**: All code must run in project-specific virtual environments (venv, virtualenv, conda). Never use global system environment.
2. **Real Permission Testing**: Must use real test accounts for authentication/authorization testing. Never mock permission functions.
   - Test account: `testuser` / `testpassword123` / `testuser@example.com`
   - This account is fixed and should be remembered across sessions.
3. **Git Version Control**: Each feature must be committed with semantic versioning and detailed change descriptions following Conventional Commits.
4. **Plan.md Hierarchical Management**: Plan documents require version control with hierarchical storage in `plan/` directory, supporting version rollback.

## Common Commands

### Running Tools as Scripts
```bash
# Check environment (virtual env, test account, dependencies)
python env_check.py

# Run test account usage example
python test_account_example.py

# Execute full workflow demonstration
python full_example.py
```

### Using Tools as Python Modules
```python
# Environment validation
from env_check import check_virtual_environment, check_test_account_config
check_virtual_environment()
check_test_account_config()

# Git operations with standardized commits
from git_tools import GitCommitManager
manager = GitCommitManager(".")
manager.commit_feature(
    feature_id="F-1.1",
    feature_name="Feature description",
    changes=["Change 1", "Change 2"],
    test_result="✅ 通过",
    version="v0.1.0"
)

# Plan version management
from plan_manager import PlanManager
plan_manager = PlanManager(".")
plan_manager.create_new_version(
    new_content="# Updated plan...",
    new_version="1.1.0",
    change_reason="New feature added",
    changes=["Add F-2.1"],
    affected_features=["F-2.1"]
)
```

### Typical Git Workflow with Coding Skill
```bash
# Create feature branch (manual Git)
git checkout -b feature/F-1.1

# After implementing and testing, commit using GitCommitManager
# (See Python module example above)

# Merge to main (manual Git or use manager.merge_to_main())
git checkout main
git merge --no-ff feature/F-1.1 -m "Merge F-1.1"
git branch -d feature/F-1.1
```

## Architecture and Structure

### Project Directory Structure (when applying Coding Skill)
```
project/
├── plan/                    # Plan document management
│   ├── current -> versions/plan_v1.0.0.md
│   ├── versions/           # All versioned Plan files
│   ├── changes/            # Change records
│   ├── commits/            # Commit records
│   ├── features/           # Detailed feature designs
│   └── reviews/            # Review records
├── src/                    # Source code
├── tests/                  # Test code
├── .env                    # Environment variables (test account)
├── requirements.txt        # Python dependencies
└── plan.md                 # Current plan (symlink to plan/current)
```

### Tool Components
- **env_check.py**: Validates virtual environment, test account configuration, project dependencies, and structure.
- **git_tools.py**: Manages Git operations with standardized commit messages, feature branching, and version tagging.
- **plan_manager.py**: Handles Plan.md versioning, change tracking, and rollback functionality.
- **test_account_example.py**: Demonstrates proper permission testing with real accounts (not mocks).
- **full_example.py**: Complete workflow demonstration.

**Note**: These tools are Python modules designed to be imported and used programmatically. While documentation mentions command-line arguments (e.g., `--feature`, `--version`), the current implementation provides library functions; CLI wrappers can be added as needed.

### Plan Document Template
The `plan_template.md` provides a structured template with sections for:
- Project overview and goals
- Technical architecture and stack
- Environment configuration
- Feature breakdown with IDs (e.g., F-1.1), descriptions, inputs/outputs, test cases
- Implementation timeline
- Testing strategy
- Risk assessment

## Applying Coding Skill to New Projects

1. **Copy template**: `cp plan_template.md plan.md`
2. **Edit plan.md**: Fill in project details, break down features, get user approval.
3. **Initialize environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
4. **Set up test account**: Add `TEST_USERNAME=testuser`, `TEST_PASSWORD=testpassword123`, `TEST_EMAIL=testuser@example.com` to `.env`.
5. **Initialize Git**: `git init` and optionally create `.gitignore` using `GitCommitManager` from `git_tools.py`.
6. **Initialize Plan directory**: Use `PlanManager` from `plan_manager.py` to set up structure.
7. **Develop features**: For each feature ID (e.g., F-1.1):
   - Create branch: `git checkout -b feature/F-1.1`
   - Implement and test with real account (no mocking)
   - Commit using `GitCommitManager.commit_feature()` with feature ID, description, changes, test result, and version
   - Merge to main using `GitCommitManager.merge_to_main()` or manual Git
8. **Update Plan**: Use `PlanManager.create_new_version()` when significant changes occur; record changes and affected features.

## Important Notes for Claude Code

- **Always use virtual environment**: Check `sys.prefix != sys.base_prefix` or `VIRTUAL_ENV` environment variable.
- **Never mock permissions**: Use the fixed test account for all authentication/authorization tests.
- **Feature IDs**: Use format `F-X.Y` where X is major feature group, Y is sub-feature.
- **Plan versioning**: Follow semantic versioning for Plan documents (major.minor.patch).
- **Commit messages**: Must include feature ID, version, test results, and follow Conventional Commits.
- **Memory management**: Store approved plans and key decisions in project memory for future reference.

## Reference

- `README.md`: Complete documentation
- `SKILL.md`: Detailed skill specifications
- `QUICK_GUIDE.md`: Quick reference
- `USAGE_EXAMPLES.md`: Practical examples
- `INSTALL.md`: Installation instructions
