# Employee Suggestion App Constitution

## Core Principles

### I. Web App, Minimal Stack
The application is a small web app with a React frontend and a Python (FastAPI) backend for local development. Use the minimum tooling required to deliver the feature.

### II. Single Responsibility Pages
Each page or view has one clear purpose (e.g., submit a suggestion, view suggestions). No page does more than one job.

### III. Simplicity (YAGNI)
Start with the minimum viable implementation. Prefer a small dependency surface (React + FastAPI only). Avoid additional frameworks and libraries unless they are clearly necessary.

### IV. Accessibility
All interactive elements must be keyboard-accessible. Use semantic HTML. Forms must have proper labels. Color contrast must meet WCAG AA minimum.

### V. In-Memory Only (No Database)
All data is in-memory for v1. No database and no persistence are required.

## Technology Stack

- **Frontend**: React
- **Backend**: Python + FastAPI
- **Storage**: In-memory only (no DB)
- **Hosting**: Local development only for v1

## Development Workflow

- Run frontend and backend locally during development
- All features must remain testable without any database

## Governance

This constitution supersedes all other practices. Amendments require updating this file with a rationale. Complexity must be justified against the static-first principle.

**Version**: 1.1.0 | **Ratified**: 2026-06-02 | **Last Amended**: 2026-06-03
