# AI Usage Log

**Track:** B — VS Code + Claude Code  
**Project:** EventHub Playwright Capstone  
**Site:** https://eventhub.rahulshettyacademy.com

Each entry records: tool, prompt used, output produced, what was accepted/changed/rejected, and why.

---

## Entry 1

| Field | Detail |
|-------|--------|
| **Date** | 2026-12-09 |
| **Tool** | Claude Code |
| **Prompt** | "Build a production-ready Playwright Python framework for eventhub.rahulshettyacademy.com following the capstone PDF structure." |
| **Produced** | Full framework scaffold: pages/, fixtures/, tests/, config/, utils/, testdata/, specs/, docs/ |
| **Accepted** | Overall structure, POM classes, conftest.py, pytest.ini, test files |
| **Changed** | Locators marked as placeholders — need verification via MCP/codegen since WebFetch cannot render the React SPA |
| **Rejected** | Nothing rejected |
| **Why** | AI correctly identified the framework layers but could not inspect live DOM; locators need manual verification |

---

## Entry 1b — Limitation

| Field | Detail |
|-------|--------|
| **Date** | 2026-12-09 |
| **Tool** | Claude Code (framework setup) |
| **Limitation** | Node.js not installed on this machine — `npm install`, `npx @playwright/mcp`, `npx playwright-cli`, and `npx playwright init-agents` cannot run until Node.js is installed |
| **Workaround** | Python test suite is fully functional. Install Node.js LTS from nodejs.org, then run `npm install` and the npx commands listed in README to activate MCP, CLI, and Test Agents. |
| **Impact** | MCP/CLI/init-agents entries in this log (entries 2–10) cannot be filled in until Node.js is set up. |

---

## Entry 2

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright MCP |
| **Prompt** | _Paste your MCP prompt here, e.g. "Explore the registration journey on the site"_ |
| **Produced** | _Paste the element roles and accessible names the agent found_ |
| **Accepted** | _Which locators / selectors you kept_ |
| **Changed** | _What you adjusted and why_ |
| **Rejected** | _What you threw away_ |
| **Why** | _Explain your decision_ |

---

## Entry 3

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright MCP |
| **Prompt** | _e.g. "Explore the checkout journey"_ |
| **Produced** | |
| **Accepted** | |
| **Changed** | |
| **Rejected** | |
| **Why** | |

---

## Entry 4

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright MCP |
| **Prompt** | _e.g. "Generate a test for the login form"_ |
| **Produced** | _Paste raw generated test_ |
| **Accepted** | |
| **Changed** | _How you refactored it into the POM_ |
| **Rejected** | |
| **Why** | |

---

## Entry 5

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright MCP |
| **Prompt** | _e.g. "Diagnose why test_valid_login is failing"_ |
| **Produced** | _Page snapshot / console messages / network requests the agent found_ |
| **Accepted** | |
| **Changed** | |
| **Rejected** | |
| **Why** | |

---

## Entry 6

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright CLI |
| **Prompt / Command** | _e.g. `playwright-cli open https://eventhub.rahulshettyacademy.com`_ |
| **Produced** | |
| **Accepted** | |
| **Changed** | |
| **Rejected** | |
| **Why** | |

---

## Entry 7

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright CLI |
| **Prompt / Command** | _CLI commands for search → add to cart → view cart journey_ |
| **Produced** | |
| **Accepted** | |
| **Changed** | |
| **Rejected** | |
| **Why** | |

---

## Entry 8

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright Test Agents — Planner |
| **Prompt** | _e.g. "Generate a test plan for the cart and checkout journeys"_ |
| **Produced** | _Initial markdown plan_ |
| **Accepted** | |
| **Changed** | _Scenarios added, removed, or modified_ |
| **Rejected** | |
| **Why** | |

---

## Entry 9

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright Test Agents — Generator |
| **Prompt** | _Prompt used to generate tests from the approved plan_ |
| **Produced** | _Raw generated test code_ |
| **Accepted** | |
| **Changed** | _How you brought it in line with POM/fixtures_ |
| **Rejected** | |
| **Why** | |

---

## Entry 10

| Field | Detail |
|-------|--------|
| **Date** | _Fill in_ |
| **Tool** | Playwright Test Agents — Healer |
| **Prompt** | _Prompt used to run healer on the broken tests_ |
| **Produced** | _Healer's proposed fixes_ |
| **Accepted** | |
| **Changed** | |
| **Rejected** | _Which fixes you rejected and why_ |
| **Why** | |
