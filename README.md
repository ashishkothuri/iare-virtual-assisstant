# IARE Student Information Desk

A small browser-based information desk for students and visitors of the Institute of Aeronautical Engineering (IARE). It provides quick answers to common campus questions and points visitors to official college channels for details that may change.

## Features

- Responsive layout for desktop and mobile screens.
- Question-and-answer panel with shortcuts for common topics.
- Keyword-based responses covering admissions, departments, placements, facilities, events, fees and contact information.
- Campus photo gallery using images already in this repository.
- Links to the official IARE website.
- User messages are rendered as text, not injected as HTML.
- Runs entirely in the browser; no server or API key is required.

## Run locally

```bash
git clone https://github.com/ashishkothuri/iare-virtual-assisstant.git
cd iare-virtual-assisstant
python -m http.server 8000
```

Open http://localhost:8000 in your browser. You can also open `index.html` directly.

## Project structure

```text
iare-virtual-assisstant/
├── index.html
├── campus1.jpg
├── campus2.jpg
├── campus3.jpg
├── campus4.jpg
├── campus5.jpg
├── campus6.jpg
├── campus7.jpg
└── README.md
```

## Updating the answers

The local question-and-answer entries are in the `knowledge` array in `index.html`. Add a set of keywords and a response for each new topic. Check the information against a current official source before publishing it.

## Important note

This is a student-built information interface, not an official college service. The built-in answers are general guidance. Fees, admission rules, placement figures, event schedules and contact details can change; confirm current information with the college administration or its official website: https://www.iare.ac.in/

## Technologies

- HTML5
- CSS3
- Vanilla JavaScript
