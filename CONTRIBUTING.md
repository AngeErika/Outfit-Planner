# Contributing to Outfit Planner

Thank you for your interest in contributing to Outfit Planner! 🎀

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear description of the bug
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)
- Your environment (OS, browser, Python version)

### Suggesting Features

We welcome feature suggestions! Please open an issue with:
- A clear description of the feature
- Use cases and benefits
- Any implementation ideas you have

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
   - Follow the existing code style
   - Add comments for complex logic
   - Test your changes thoroughly
4. **Commit your changes**
   ```bash
   git commit -m "Add: description of your changes"
   ```
5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Open a Pull Request**

### Code Style Guidelines

#### Python (Backend)
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to functions
- Keep functions focused and concise

#### JavaScript (Frontend)
- Use ES6+ syntax
- Use async/await for asynchronous operations
- Add comments for complex logic
- Use meaningful variable names

#### CSS
- Use consistent naming conventions
- Group related styles together
- Comment sections clearly

### Testing

Before submitting a PR:
- Test all API endpoints
- Verify frontend functionality
- Check for console errors
- Test on different browsers (Chrome, Firefox, Safari)

### Database Changes

If your changes affect the database:
- Document schema changes
- Provide migration scripts
- Update the README with new schema information

## Development Setup

1. Clone your fork
   ```bash
   git clone https://github.com/your-username/OutfitPlannerpy.git
   cd OutfitPlannerpy
   ```

2. Set up virtual environment
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Configure database
   - Update credentials in `OutfitplannerBackend/OutfitPlannerApp.py`
   - Create database and tables (see README)

5. Run the application
   ```bash
   python OutfitplannerBackend/OutfitPlannerApp.py
   ```

## Commit Message Guidelines

Use clear and descriptive commit messages:
- `Add:` for new features
- `Fix:` for bug fixes
- `Update:` for updates to existing features
- `Refactor:` for code refactoring
- `Docs:` for documentation changes
- `Style:` for formatting changes

Example:
```
Add: user profile picture upload feature
Fix: wardrobe items not displaying after login
Update: improve outfit generation algorithm
```

## Questions?

If you have questions, feel free to:
- Open an issue
- Contact the maintainers
- Check the README for documentation

Thank you for contributing! 💕
