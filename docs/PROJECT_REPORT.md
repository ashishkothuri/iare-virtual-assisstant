# Project Report: IARE Student Information Desk

## Abstract
The IARE Student Information Desk is a responsive browser-based interface that helps students and visitors navigate common college information topics. It combines a simple question-and-answer interaction, topic shortcuts, campus imagery and links to official college channels.

## Problem statement
Students and visitors may need to search across multiple college pages to locate basic information. This prototype brings common topics into one lightweight interface and directs users to official sources when information may change.

## Objectives
- Provide a responsive information interface for desktop and mobile screens.
- Offer quick topic shortcuts and a text-based question flow.
- Cover common areas such as admissions, academics, placements, facilities, events, fees and contact information.
- Use campus images stored in the repository.
- Avoid presenting unverified changing information as authoritative.

## Design and implementation
The application is a static single-page website built with HTML5, CSS3 and vanilla JavaScript. The question handler matches user text against a small local keyword-and-response knowledge list. User-entered text is inserted with DOM text APIs rather than interpreted as HTML. No backend, external AI model or API key is used.

## Main components
- Navigation and introductory section.
- Question panel with message history and suggested prompts.
- Local keyword response function.
- Campus image gallery.
- Official website links and contact footer.

## Testing
The repository includes automated smoke tests for required page sections, local gallery assets and safe text rendering. GitHub Actions runs these checks for pushes and pull requests. Manual browser checks should also be completed on desktop and mobile before a public demonstration.

## Limitations
The assistant is rule-based, not an AI chatbot. It does not connect to a college database, authenticate users or retrieve live notices. Responses are general guidance and may become outdated. Current fees, admissions, placement figures, schedules and contact information must be confirmed through official IARE channels.

## Future improvements
- Add a reviewed, maintainable knowledge file separated from the page markup.
- Add accessibility checks and broader browser testing.
- Add an admin workflow for updating verified notices.
- Consider a backend or retrieval service only if there is a reliable source of approved college information.

## Conclusion
The project provides a lightweight front-end demonstration of a student information desk. It prioritises clear navigation, responsive layout and safe handling of user-entered text while directing users to official sources for current information.
