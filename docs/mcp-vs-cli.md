# MCP vs CLI Comparison

**Task compared:** Explore the events listing and add-to-cart journey on EventHub

---

## Side-by-side Comparison

| Dimension | Playwright MCP | Playwright CLI |
|-----------|---------------|----------------|
| **Steps taken** | _Fill in after running MCP session_ | _Fill in after running CLI session_ |
| **Time to complete** | _Fill in_ | _Fill in_ |
| **Context / token use** | _Fill in if reported by tool_ | N/A |
| **Output format** | Structured element roles + accessible names | Command output + screenshots/traces |
| **Interactivity** | Conversational — you describe goals | Imperative — you issue exact commands |
| **Best for** | Discovery, locator strategy, diagnosing failures | Scripted journeys, storage state, tracing |

---

## MCP Session Summary

_Paste your MCP conversation highlights here: prompts used, elements discovered, locators decided._

---

## CLI Command History

```
# Install CLI and skills (run once)
npm install
npx playwright-cli install --skills

# Open the site
npx playwright-cli open https://eventhub.rahulshettyacademy.com

# Take a snapshot of the page
npx playwright-cli snapshot

# Navigate to events
npx playwright-cli click "text=Events"
npx playwright-cli snapshot

# Book first event
npx playwright-cli click "button:has-text('Book')"
npx playwright-cli screenshot cart-journey-1.png

# Start a named session with saved login state
npx playwright-cli open --session=logged-in https://eventhub.rahulshettyacademy.com/login
npx playwright-cli type "[name=email]" "testuser@mailinator.com"
npx playwright-cli type "[type=password]" "Test@12345"
npx playwright-cli click "button[type=submit]"
npx playwright-cli save-session logged-in

# Reuse saved session
npx playwright-cli open --session=logged-in https://eventhub.rahulshettyacademy.com/events

# Record a trace
npx playwright-cli tracing-start
npx playwright-cli open https://eventhub.rahulshettyacademy.com/events
npx playwright-cli click "button:has-text('Book')"
npx playwright-cli tracing-stop reports/trace-cart-journey.zip
npx playwright show-trace reports/trace-cart-journey.zip
```

---

## Recommendation

**Use MCP when:**
- You are starting a new test suite and need to discover locators without writing code
- A test is failing and you want to inspect live DOM, console errors, and network requests conversationally
- You want to generate a first-draft test quickly

**Use CLI when:**
- You need a reproducible, scripted journey you can run repeatedly
- You want to record a trace for debugging or evidence
- You are reusing a logged-in session via storage state
- You need to compare a specific flow before and after a UI change
