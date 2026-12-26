# Search before pagination

Find every title containing “ошибка” across mixed-case Cyrillic text. The API applies the filter before the page boundary and uses the issue ID to break ties.

```mermaid
flowchart LR
    A[Browser] --> B[Session and project ownership]
    B --> C[Status and priority filters]
    C --> D[Unicode substring match]
    D --> E[Stable order and page]
    E --> F[JSON list]
```

## Try it

After signing in, try `GET /api/projects/1/issues?q=ошибка&sort=asc&limit=10&offset=0`. For the next page use `offset=10`. The array format is unchanged. Omitting the limit preserves the full list for the existing UI. Limits range from 1 to 100.

SQLite calls Python casefold on candidate titles. The query treats percent signs and underscores literally. Matching still scans candidate titles, but the application only materializes the requested page. Edits between requests can shift offset pages.

[Query](../app/services/board.py) · [Pagination regression](../tests/test_pagination.py) · [Rollback and session tests](../tests/test_extended.py)

## Logical data model

```mermaid
erDiagram
    USERS ||--o{ SESSIONS : starts
    USERS ||--o{ PROJECTS : owns
    PROJECTS ||--o{ ISSUES : contains
    ISSUES ||--|{ STATUS_HISTORY : records
    USERS ||--o{ STATUS_HISTORY : changes
```
