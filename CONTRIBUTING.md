# Contributing to AutoCommit

Thank you for your interest in contributing to AutoCommit! This document provides guidelines and information for contributors.

*Developed by Alqudimi Technology - All rights reserved*

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [Contributing Guidelines](#contributing-guidelines)
5. [Pull Request Process](#pull-request-process)
6. [Coding Standards](#coding-standards)
7. [Testing](#testing)
8. [Documentation](#documentation)
9. [Community](#community)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inclusive environment for all contributors, regardless of background, experience level, gender, gender identity and expression, sexual orientation, disability, personal appearance, body size, race, ethnicity, age, religion, or nationality.

### Our Standards

Examples of behavior that contributes to creating a positive environment include:

- Using welcoming and inclusive language
- Being respectful of differing viewpoints and experiences
- Gracefully accepting constructive criticism
- Focusing on what is best for the community
- Showing empathy towards other community members

### Unacceptable Behavior

Examples of unacceptable behavior include:

- The use of sexualized language or imagery and unwelcome sexual attention or advances
- Trolling, insulting/derogatory comments, and personal or political attacks
- Public or private harassment
- Publishing others' private information without explicit permission
- Other conduct which could reasonably be considered inappropriate in a professional setting

### Enforcement

Instances of abusive, harassing, or otherwise unacceptable behavior may be reported by contacting the project team at conduct@alqudimi.tech. All complaints will be reviewed and investigated promptly and fairly.

## Getting Started

### Prerequisites

Before contributing, ensure you have:

- Git installed and configured
- Python 3.8+ installed
- Node.js 16+ installed
- Docker and Docker Compose (for containerized development)
- A GitHub account
- Basic knowledge of Python, JavaScript/TypeScript, and React

### Finding Issues to Work On

1. **Good First Issues**: Look for issues labeled `good first issue` for beginner-friendly tasks
2. **Help Wanted**: Issues labeled `help wanted` are ready for community contributions
3. **Bug Reports**: Help fix reported bugs and improve stability
4. **Feature Requests**: Implement new features that have been approved by maintainers

### Reporting Issues

When reporting issues, please include:

1. **Clear Title**: Descriptive title summarizing the issue
2. **Environment**: OS, Python version, Node.js version, browser (if applicable)
3. **Steps to Reproduce**: Detailed steps to reproduce the issue
4. **Expected Behavior**: What you expected to happen
5. **Actual Behavior**: What actually happened
6. **Screenshots**: If applicable, add screenshots to help explain the problem
7. **Additional Context**: Any other relevant information

## Development Setup

### Local Development Environment

1. **Fork and Clone**:
   ```bash
   git clone https://github.com/Alqudimi/AutoCommit.git
   cd AutoCommit
   ```

2. **Backend Setup**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Frontend Setup**:
   ```bash
   cd frontend
   npm install
   cp .env.example .env.local
   # Edit .env.local with your configuration
   ```

4. **Database Setup**:
   ```bash
   # Using Docker (recommended)
   docker run --name autocommit-postgres -e POSTGRES_PASSWORD=password -e POSTGRES_DB=autocommit -p 5432:5432 -d postgres:15

   # Or install PostgreSQL locally and create database
   createdb autocommit
   ```

5. **Initialize Database**:
   ```bash
   cd backend
   python -c "from app import create_app; from models import init_db; app = create_app(); init_db(app)"
   ```

### Docker Development Environment

1. **Clone Repository**:
   ```bash
   git clone https://github.com/Alqudimi/AutoCommit.git
   cd AutoCommit
   ```

2. **Environment Configuration**:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start Development Environment**:
   ```bash
   docker-compose up -d
   ```

4. **Access Services**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000
   - Database: localhost:5432

## Contributing Guidelines

### Types of Contributions

1. **Bug Fixes**: Fix existing bugs and improve stability
2. **Feature Development**: Implement new features and enhancements
3. **Documentation**: Improve documentation, guides, and examples
4. **Testing**: Add tests and improve test coverage
5. **Performance**: Optimize performance and efficiency
6. **Security**: Identify and fix security vulnerabilities

### Contribution Workflow

1. **Create Issue**: For significant changes, create an issue first to discuss the approach
2. **Fork Repository**: Fork the repository to your GitHub account
3. **Create Branch**: Create a feature branch from `main`
4. **Make Changes**: Implement your changes following coding standards
5. **Add Tests**: Add or update tests for your changes
6. **Update Documentation**: Update relevant documentation
7. **Commit Changes**: Use conventional commit messages
8. **Push Branch**: Push your branch to your fork
9. **Create Pull Request**: Submit a pull request with detailed description

### Branch Naming Convention

Use descriptive branch names with prefixes:

- `feature/add-user-authentication`
- `fix/resolve-memory-leak`
- `docs/update-api-reference`
- `test/add-integration-tests`
- `refactor/optimize-database-queries`

## Pull Request Process

### Before Submitting

1. **Sync with Main**: Ensure your branch is up-to-date with the main branch
2. **Run Tests**: All tests must pass
3. **Code Quality**: Run linting and formatting tools
4. **Documentation**: Update relevant documentation
5. **Changelog**: Add entry to CHANGELOG.md for significant changes

### Pull Request Template

When creating a pull request, include:

```markdown
## Description
Brief description of changes made.

## Type of Change
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Checklist
- [ ] Code follows project style guidelines
- [ ] Self-review of code completed
- [ ] Code is commented, particularly in hard-to-understand areas
- [ ] Corresponding changes to documentation made
- [ ] No new warnings introduced
```

### Review Process

1. **Automated Checks**: CI/CD pipeline runs automated tests and checks
2. **Code Review**: Maintainers review code for quality, style, and functionality
3. **Feedback**: Address any feedback or requested changes
4. **Approval**: Once approved, the PR will be merged by maintainers

## Coding Standards

### Python (Backend)

1. **Style Guide**: Follow PEP 8 guidelines
2. **Formatting**: Use `black` for code formatting
3. **Linting**: Use `flake8` for linting
4. **Type Hints**: Use type hints where appropriate
5. **Docstrings**: Use Google-style docstrings

```python
def generate_commit_message(diff: str, template: str = "conventional") -> List[str]:
    """Generate commit messages from git diff.
    
    Args:
        diff: Git diff output as string
        template: Commit message template to use
        
    Returns:
        List of generated commit messages
        
    Raises:
        ValueError: If diff is empty or invalid
    """
    pass
```

### JavaScript/TypeScript (Frontend)

1. **Style Guide**: Use ESLint configuration
2. **Formatting**: Use Prettier for code formatting
3. **Type Safety**: Use TypeScript for type safety
4. **Components**: Use functional components with hooks
5. **Naming**: Use camelCase for variables, PascalCase for components

```typescript
interface CommitMessage {
  message: string;
  template: string;
  confidence: number;
}

const CommitGenerator: React.FC = () => {
  const [messages, setMessages] = useState<CommitMessage[]>([]);
  
  const generateMessages = async (diff: string): Promise<void> => {
    // Implementation
  };
  
  return (
    <div className="commit-generator">
      {/* Component JSX */}
    </div>
  );
};
```

### Commit Message Convention

Use conventional commit format:

```
type(scope): description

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
feat(api): add commit message generation endpoint
fix(ui): resolve responsive layout issues on mobile
docs(readme): update installation instructions
test(backend): add unit tests for GitHub integration
```

## Testing

### Backend Testing

1. **Unit Tests**: Test individual functions and methods
2. **Integration Tests**: Test API endpoints and database interactions
3. **Coverage**: Maintain minimum 80% test coverage

```bash
# Run tests
cd backend
python -m pytest

# Run with coverage
python -m pytest --cov=. --cov-report=html
```

### Frontend Testing

1. **Unit Tests**: Test individual components and utilities
2. **Integration Tests**: Test component interactions
3. **E2E Tests**: Test complete user workflows

```bash
# Run tests
cd frontend
npm test

# Run E2E tests
npm run test:e2e
```

### Test Guidelines

1. **Descriptive Names**: Use descriptive test names
2. **Arrange-Act-Assert**: Follow AAA pattern
3. **Mock External Dependencies**: Mock API calls and external services
4. **Test Edge Cases**: Include tests for error conditions and edge cases

## Documentation

### Types of Documentation

1. **Code Comments**: Inline comments for complex logic
2. **API Documentation**: OpenAPI/Swagger specifications
3. **User Guides**: Step-by-step tutorials for users
4. **Developer Guides**: Technical documentation for contributors
5. **README Files**: Project overview and quick start guides

### Documentation Standards

1. **Clear Language**: Use clear, concise language
2. **Examples**: Include practical examples
3. **Up-to-Date**: Keep documentation synchronized with code
4. **Accessibility**: Ensure documentation is accessible to all users

### Updating Documentation

When making changes that affect:

- **API**: Update OpenAPI specifications
- **Features**: Update user guides and README
- **Setup**: Update installation and deployment guides
- **Configuration**: Update configuration documentation

## Community

### Communication Channels

1. **GitHub Issues**: Bug reports and feature requests
2. **GitHub Discussions**: General questions and community discussions
3. **Email**: Direct contact at contribute@alqudimi.tech
4. **Discord**: Real-time chat and collaboration (coming soon)

### Getting Help

1. **Documentation**: Check existing documentation first
2. **Search Issues**: Search existing issues for similar problems
3. **Ask Questions**: Create a discussion or issue for help
4. **Community**: Engage with other contributors

### Recognition

Contributors are recognized through:

1. **Contributors List**: Listed in README and documentation
2. **Release Notes**: Mentioned in release notes for significant contributions
3. **Special Recognition**: Outstanding contributors may receive special recognition

## License

By contributing to AutoCommit, you agree that your contributions will be licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

Thank you for contributing to AutoCommit! Your efforts help make this project better for everyone.

*For questions about contributing, contact us at eng7mi@gmail.com *

