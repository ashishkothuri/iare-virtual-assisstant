# IARE Student Information Desk

A responsive, browser-based information desk for students and visitors of the Institute of Aeronautical Engineering (IARE). It brings common topics into one page and points users to official college channels for information that may change.

## Features
- Responsive desktop and mobile layout.
- Keyword-based question-and-answer panel with suggested prompts.
- Topics covering admissions, departments, placements, facilities, hostel, events, fees and contact information.
- Campus gallery using images stored in this repository.
- Official IARE website links.
- Safe text rendering for user-entered messages.
- No server, API key or third-party runtime dependency required.

## Run locally
```bash
git clone https://github.com/ashishkothuri/iare-virtual-assisstant.git
cd iare-virtual-assisstant
python -m http.server 8000
```
Open http://localhost:8000. Alternatively, open `index.html` directly in a modern browser.

## Project structure
```text
iare-virtual-assisstant/
├── index.html
├── campus1.jpg ... campus7.jpg
├── tests/
│   └── test_site.py
├── docs/
│   ├── PROJECT_REPORT.md
│   └── USER_GUIDE.md
└── .github/workflows/site-checks.yml
```

## Automated checks
Run locally:
```bash
python -m unittest discover -s tests -v
```
GitHub Actions runs the smoke tests on pushes and pull requests to `main`. These checks validate key page elements, local gallery assets and safe text rendering; they do not replace manual browser testing.

## How the question panel works
The response list is stored in the `knowledge` array in `index.html`. The page searches for matching keywords and displays a predefined response. Add or update a topic there, then test common and unmatched questions.

## Documentation
- [User guide](docs/USER_GUIDE.md)
- [Project report](docs/PROJECT_REPORT.md)

## Important scope note
This is a student-built front-end prototype, not an official college service or a live AI chatbot. It uses local keyword matching and does not connect to a college database, live notices or an AI API. Fees, admission rules, placement figures, event schedules and contact details can change; verify them with the college administration or the [official IARE website](https://www.iare.ac.in/).

## Technology
HTML5, CSS3 and vanilla JavaScript.
