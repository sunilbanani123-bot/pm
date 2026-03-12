# High level steps for project

## Part 1: Plan ✅

The goal of this phase is to agree the detailed roadmap before any code changes occur.  
Each subsequent part will have its own checklist, tests and success criteria so progress can be measured consistently.

- [ ] Read the business requirements and limitations in `AGENTS.md` and this plan; note any questions.
- [ ] Explore the existing frontend code and tests to understand current functionality.
- [ ] **Create `frontend/AGENTS.md`** describing the components, helper libraries, test setup, and how the demo works.
- [ ] Break out Parts 2–10 below into explicit sub‑steps (see headings further down).
- [ ] Circulate this plan to the user and obtain explicit approval before moving forward.

**Success criteria:** this document contains a checklist for every phase, `frontend/AGENTS.md` exists, and the user has confirmed the plan is acceptable.

---

## Part 2: Scaffolding 🏗️

Initial infrastructure for the backend and container environment.

- [ ] Add a `backend/` directory with a minimal FastAPI app (`main.py`) that
  - serves a static `index.html` from a `static/` subfolder
  - exposes a sample `/api/hello` JSON endpoint returning `{message: "hello"}`
- [ ] Create `Dockerfile` (and optional `docker-compose.yml`) to build the Python
  container using `uv` for package management.
- [ ] Write `scripts/start.ps1` and `scripts/stop.ps1` that build/launch and shut
  down the container on Windows (mirror versions for Mac/Linux if desired).
- [ ] Confirm that running the container locally returns the static page at `/`
  and the `/api/hello` endpoint works.
- [ ] Add automated tests (pytest) verifying the FastAPI app responds correctly
  and that the database file is created when first started (even if empty).

**Success criteria:** "hello world" page serves in Docker and the sample API
works, scripts can start/stop the environment, and tests pass in CI. Aim for about 80% coverage by prioritizing meaningful tests rather than chasing a number.

---

## Part 3: Add in Frontend 🎨

Integrate the existing Next.js demo into the backend.

- [ ] Update the build process: run `npm run build` in `frontend/`, copy output to
  `backend/static/` as part of a container build step.
- [ ] Configure FastAPI to serve the compiled Next.js assets at `/`.
- [ ] Add tests that spin up the backend and fetch `/`, verifying that the
  Kanban board markup (e.g. a column title) is present.

**Success criteria:** visiting `http://localhost/` shows the demo Kanban
interface from the frontend when running in Docker; tests exercise this path. Strive for roughly 80% coverage by covering key integration points without writing unneeded tests.

---

## Part 4: Add in a fake user sign in experience 🔐

Protect the board behind simple authentication.

- [ ] Implement login page/component in frontend accepting hard‑coded
  credentials (`user`/`password`); store auth state in memory (no token).
- [ ] Add backend routes for `/api/login` and `/api/logout`; session can be
  tracked in memory or using a signed cookie.
- [ ] Ensure accessing `/` without authentication redirects to login.
- [ ] Add logout link/button to frontend.
- [ ] Write tests (frontend+backend) verifying:
  - invalid credentials are rejected
  - valid credentials grant access and logout returns to login page

**Success criteria:** user must authenticate before seeing board, with tests
covering the flow. Coverage should be around 80%, focusing on critical auth paths.

---

## Part 5: Database modeling 🗄️

Design how the Kanban data is stored in SQLite as JSON.

- [ ] Propose a schema (tables/columns) capturing users and their board
  JSON payload.  Keep it simple: one row per user with a JSON field.
- [ ] Document the schema and reasoning in `docs/DATABASE_SCHEMA.md` (Markdown).
- [ ] Request user sign‑off on the schema before proceeding.

**Success criteria:** `DATABASE_SCHEMA.md` exists with clear explanation and has
been approved by user.

---

## Part 6: Backend 📡

CRUD API for Kanban boards.

- [ ] Add SQLite helper code to open/create database and read/write JSON.
- [ ] Implement authenticated endpoints:
  - `GET /api/kanban` – return current board JSON for logged‑in user
  - `POST /api/kanban` – accept updated JSON and save it
- [ ] Ensure the database file is created automatically when missing.
- [ ] Write unit tests exercising both endpoints and verifying persistence.

**Success criteria:** authenticated requests can read and update the Kanban,
tests confirm the data is stored between restarts.

---

## Part 7: Frontend + Backend 🔄

Wire the UI to the real API.

- [ ] Change frontend data layer to fetch initial board from `/api/kanban` and
  POST updates whenever the board changes (drag/drop, rename, add, delete).
- [ ] Maintain in‑memory state for responsiveness; pessimistically update on
  server success or rollback on failure.
- [ ] Add e2e/integration tests (e.g. Playwright) that exercise a user moving a
  card and reloading the page to ensure the change persisted.

**Success criteria:** state flows correctly from backend to frontend and back,
and persistence survives page reloads.

---

## Part 8: AI connectivity 🤖

Enable backend to call OpenRouter.

- [ ] Add configuration for `OPENROUTER_API_KEY` read from `.env`.
- [ ] Implement a simple endpoint `/api/ai/test` that forwards a fixed prompt
  ("2+2") to OpenRouter and returns the LLM reply.
- [ ] Add a test that mocks the network call or uses a real key to verify the
  integration.

**Success criteria:** backend can reach OpenRouter and return a valid
response; tests demonstrate the call works.

---

## Part 9: Structured LLM outputs 🧩

Design and implement the format for AI instructions.

- [ ] Define a JSON schema for the LLM’s responses, containing:
  ```json
  {
    "message": "string",      // text to show user
    "kanbanUpdate": { ... }?,   // optional partial board diff or full board
  }
  ```
- [ ] Document schema in `docs/STRUCTURED_OUTPUT.md` and strive for clarity.
- [ ] Extend `/api/ai/chat` endpoint to send current board JSON, user query,
  and conversation history, then parse the structured output.
- [ ] Add unit tests that simulate various structured responses and ensure the
  backend handles them correctly (updating the database if an update exists).

**Success criteria:** backend reliably processes structured output and can
trigger Kanban updates; schema documentation is in place and reviewed.

---

## Part 10: AI chat sidebar 🗨️

Front‑end experience for talking with the assistant.

- [ ] Add a collapsible sidebar component containing a chat UI.
- [ ] On submit, POST user input to `/api/ai/chat` and display the
  `message` text reply.
- [ ] If the backend included `kanbanUpdate` in its response, merge the
  changes into the board state and refresh the UI automatically.
- [ ] Write frontend integration tests verifying conversation flow and that
  bot‑initiated board edits appear in the UI.

**Success criteria:** user can chat with the AI, see replies, and the board
is modified when the AI includes updates.  All tests pass.

---

> Once Part 1 is approved, implement tasks sequentially following this plan.