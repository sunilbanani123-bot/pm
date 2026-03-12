# Frontend Code Overview

This document describes the current frontend demo that ships with the Project Management MVP.
It is purely client‑side React/Next.js code used in the early stages of the project.

## Structure

- **pages/**
  - _none yet; the demo uses the new app router under `src/app`._

- **src/app/**
  - `layout.tsx` – root layout; renders children
  - `page.tsx` – entry point that simply renders the `KanbanBoard` component
  - `globals.css` – global styles using the colour scheme defined in AGENTS.md

- **src/components/**
  - `KanbanBoard.tsx` – main board component; holds state, drag/drop logic, and renders columns
  - `KanbanColumn.tsx` – renders a single column with its cards, rename/input form, add/delete controls
  - `KanbanCard.tsx` – card detail display (used within a column)
  - `KanbanCardPreview.tsx` – lightweight preview component used during drag operations
  - `NewCardForm.tsx` – form for creating a new card inside a column
  - `KanbanBoard.test.tsx` – Vitest/React Testing Library tests covering UI interactions

- **src/lib/**
  - `kanban.ts` – helper types and functions (board data model, `moveCard`, `createId`, initial sample data)
  - `kanban.test.ts` – unit tests for the data helpers

- **tests/**
  - `kanban.spec.ts` – integration tests (Vitest or Playwright) located outside of `src` for higher‑level scenarios

- **configuration**
  - `package.json`, `tsconfig.json`, `vitest.config.ts`, `eslint.config.mjs`, etc. are standard Next.js/TS setup.

## Current behaviour

- Clicking and dragging cards moves them between columns using `@dnd-kit/core`.
- Columns may be renamed inline.
- Cards can be added and deleted; new cards get a generated id and default details text.
- The board state is stored in local component state; no persistence or backend.

## Testing

- Unit tests verify core logic in `moveCard` and other helpers.
- Component tests exercise renaming, adding, and deleting cards, but not drag/drop.
- Integration tests in `tests/` exercise board scenarios (currently simple smoke tests).

## Notes

- All styling uses Tailwind utilities and the colour palette defined in the top‑level `AGENTS.md` document.
- The demo is intentionally minimal; future work will integrate authentication, API calls, and AI chat.

---

This file should be kept up to date as the frontend evolves and will serve as documentation for new contributors.