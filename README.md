# Flight Delay Hackathon
<!-- REPLACE THE TITLE WITH THE NAME OF THE EXERCISE -->

This repository includes a Copilot hackathon intended to give you practical experience using the tool.

## 🎯 Goal
<!-- ONE SENTENCE ABOUT THE GOAL OF THE EXERCISE -->
Build an application which will allow someone to select the day of the week and arrival airport to see the chance their flight will be delayed by more than 15 minutes.

## ✍️ Programming Languages
<!-- BULLETED LIST OF LANGUAGES INVOLVES -->
- TypeScript / JavaScript
- Python

## 💻 IDE
<!-- OPTIONALLY SPECIFY THE IDEs THAT SHOULD BE USED -->
- Visual Studio
- Visual Studio Code
- JetBrains IDEs

## 🗒️ Guide
<!-- STEP BY STEP INSTRUCTIONS DETAILING HOW TO COMPLETE THE EXERCISE -->
[GitHub Copilot](https://github.com/features/copilot) is your AI pair programmer, built to support you throughout your development experience. As with any new tool, using GitHub Copilot requires learning a few new skills. This project is built to do exactly that, to give you an opportunity to build a project, using the language and tools you typically use, with GitHub Copilot.

> **[Start hacking!](./hackathon.md)**

## Requirements

This project is configured with a [devcontainer](./.devcontainer/devcontainer.json), which can be [run locally](https://code.visualstudio.com/docs/devcontainers/containers) or in a [codespace](https://github.com/features/codespaces). Please refer to the [setup exercise](./content/0-get-started.md) for more information.

The project does assume you are familiar with programming, but is not prescriptive about language or framework choice.

## 🤝 Contributing
Contributions are warmly welcomed! ✨

To contribute to a public exercise, please refer to our contribution guidelines [here](https://github.com/ps-copilot-sandbox/.github/blob/main/.github/CONTRIBUTING.md).

To create a net new exercise, please use [this repository template](https://github.com/ps-copilot-sandbox/copilot-exercise-template).

# General Documentation

## Project Overview
This project involves analyzing flight data, building predictive models, and creating APIs to serve predictions. It also includes a frontend for user interaction.

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Node.js and npm (for frontend development)
- pip (Python package manager)

### Backend Setup
1. Navigate to the `server` directory:
   ```bash
   cd server
   ```
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the Flask server:
   ```bash
   python app.py
   ```

### Frontend Setup
1. Navigate to the `client` directory:
   ```bash
   cd client
   ```
2. Install the required Node.js dependencies:
   ```bash
   npm install
   ```
3. Start the frontend development server:
   ```bash
   npm run dev
   ```

### Data Preparation
1. Ensure the `data` directory contains the following files:
   - `flights.csv`: Raw flight data
   - `airports.csv`: Processed airport data
   - `random_forest_model.pkl`: Trained model file

2. If these files are missing, run the provided Jupyter notebooks to generate them.

## Using Swagger for API Documentation

The API documentation is automatically generated and served using Swagger. To access the Swagger UI:

1. Start the server by running the Flask application:
   ```bash
   python server/app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://localhost:5000/apidocs/
   ```

   This URL provides an interactive interface to explore and test the API endpoints.

3. Use the Swagger UI to view the available endpoints, their parameters, and example responses.

## Pre-commit Hooks

This project uses `pre-commit` hooks to enforce code quality checks. To set up the hooks locally, run the following commands:

```bash
pip install pre-commit
pre-commit install
```

The hooks will automatically run on staged files during commits. To manually run the hooks on all files, use:

```bash
pre-commit run --all-files
```

## Contribution Guidelines

### Reporting Issues
- Use the GitHub Issues tab to report bugs or request features.
- Provide a clear description and steps to reproduce the issue.

### Submitting Changes
1. Fork the repository and create a new branch for your changes.
2. Make your changes and commit them with clear commit messages.
3. Submit a pull request to the main repository.

### Code Style
- Follow PEP 8 guidelines for Python code.
- Use consistent indentation and naming conventions.

## License
This project is licensed under the MIT License. See the `LICENSE` file for details.
