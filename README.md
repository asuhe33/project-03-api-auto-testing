# REST API Automated Testing & Quality Dashboard

An automated API testing framework for [JSONPlaceholder](https://jsonplaceholder.typicode.com/) with visual HTML dashboard and AI-powered failure analysis.

## Features

- **CRUD testing** — Full coverage of GET/POST/PUT/DELETE endpoints
- **Schema validation** — Verify response structure for posts, comments, users
- **Parameterized tests** — Data-driven testing with pytest fixtures
- **AI failure analysis** — Automatic root cause diagnosis for failed tests
- **Visual dashboard** — HTML report ready for GitHub Pages deployment
- **CI/CD ready** — GitHub Actions workflow included

## Tech Stack

| Component | Technology |
|-----------|-----------|
| HTTP Client | Python requests |
| Test Runner | pytest |
| Reporting | Custom HTML + pytest-html |
| AI Analysis | Rule-based + optional LLM |
| CI/CD | GitHub Actions |

## Quick Start

```bash
pip install -r requirements.txt
pytest -v
```

## Generate Dashboard

```bash
pytest --html=reports/report.html --self-contained-html
python report_generator.py  # or use the AI dashboard
```

## Deploy to GitHub Pages

1. Push to GitHub
2. Enable Pages from `docs/` or use GitHub Actions to deploy
3. The dashboard becomes a live quality portal

## Test Coverage

| Endpoint | Method | Tests |
|----------|--------|-------|
| /posts | GET | List, by ID, not found, pagination |
| /posts/:id/comments | GET | Comments for post |
| /comments | GET | List all |
| /users | GET | List all, by ID |
| /posts | POST | Create |
| /posts/:id | PUT | Update |
| /posts/:id | DELETE | Delete, non-existent |
| Schema validation | — | Posts, comments, users |

**Total: 15+ tests** covering happy path, edge cases, and error scenarios.

## Resume Highlight

This project demonstrates:
- ✅ API testing methodology (CRUD, status codes, schemas)
- ✅ Python automation skills (requests + pytest)
- ✅ CI/CD & reporting pipeline
- ✅ AI integration for test analysis
- ✅ Vibe Coding: AI-assisted development & debugging
