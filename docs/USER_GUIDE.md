# User Guide

## Start the site
1. Install Python 3.
2. Clone the repository.
3. Open a terminal in the project directory.
4. Run `python -m http.server 8000`.
5. Open `http://localhost:8000`.

You can also open `index.html` directly in a modern browser.

## Ask a question
- Select one of the suggested topic buttons, or type a question in the input area.
- Press Enter or select **Send question**.
- Use Shift+Enter to add a new line.

## Topics covered
Admissions, departments/programmes, placements, facilities, hostel, events, fees/scholarships and contact information.

## Understand the answers
Responses are selected by keyword matching from a small local list. The page does not use a live AI service. If it cannot match a topic, it directs you to the official college website.

## Troubleshooting
- If an image is missing, confirm that the image file is in the same folder as `index.html`.
- If the page does not load at localhost:8000, confirm that the local server is running and that the terminal is in the repository folder.
- Internet access is needed for the external font and official website links; the core page runs locally.
