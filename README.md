# GitHub Activity Maintainer

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Automation](https://img.shields.io/badge/Category-Automation-blue)](https://en.wikipedia.org/wiki/Automation)

This repository contains a simple script designed to maintain consistent activity on a GitHub profile through automated weekly commits. The script updates a timestamp in a file, creating a new commit each time it runs.

## Features

*   **Automated Commits**: A Python script that modifies a file and commits the changes.
*   **Consistent Activity**: Helps maintain a regular commit history on your GitHub profile.
*   **Simple & Lightweight**: Minimal dependencies and easy to set up.

## Setup

1.  **Clone this repository**:
    ```bash
    git clone https://github.com/x0VIER/github-activity-maintainer.git
    cd github-activity-maintainer
    ```

2.  **Create a `last_update.txt` file** (it will be created automatically on first run, but you can create it manually):
    ```bash
    touch last_update.txt
    ```

3.  **Set up a GitHub Actions workflow** (or a local cron job) to run `update_activity.py` weekly. An example GitHub Actions workflow is provided below.

## GitHub Actions Workflow Example

Create a file `.github/workflows/weekly-update.yml` in your repository with the following content:

```yaml
name: Weekly Activity Update

on:
  schedule:
    - cron: '0 0 * * 0' # Runs every Sunday at 00:00 UTC
  workflow_dispatch: # Allows manual triggering

jobs:
  update-activity:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v3
        with:
          python-version: '3.x'

      - name: Run update script
        run: python update_activity.py

      - name: Commit and push changes
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add last_update.txt
          git commit -m "Automated weekly activity update: $(date)" || echo "No changes to commit"
          git push
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

## Contributing

If you have ideas for improving this activity maintainer or adding more sophisticated (yet simple) activity generation, feel free to open an issue or submit a pull request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

