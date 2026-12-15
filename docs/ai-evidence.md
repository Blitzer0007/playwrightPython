# AI Evidence Log — Where It Helped, Where It Was Wrong, How It Was Corrected

**Track:** B — VS Code + Claude Code  
**Project:** EventHub Playwright Capstone  
**Requirement:** You must show evidence of where AI helped, where it was wrong, and how you corrected it.

---

## 1. AI HELPED — Framework Scaffold

**What AI did:**  
Claude generated the entire framework skeleton in one pass: `conftest.py`, `pytest.ini`, all 7 page objects, 10 test cases, `utils/helpers.py`, test data JSON files, Allure configuration, and all documentation stubs.

**Evidence:**  
The framework went from zero files to 39 files with correct layering (POM → fixtures → tests → utils → config → docs) in a single generation.

**Value delivered:**  
Estimated 4–6 hours of repetitive scaffolding work reduced to minutes. The structure matches the capstone PDF's required layout exactly.

---

## 2. AI WAS WRONG — `to_have_title` Lambda

**What happened:**  
AI generated this assertion in `seed_test.py`:

```python
# AI-generated (WRONG)
expect(home_page.page).to_have_title(lambda t: "EventHub" in t or "Event" in t)
```

**Why it was wrong:**  
Playwright's `to_have_title()` only accepts a `str` or `re.Pattern`. Passing a lambda raises:  
```
playwright._impl._errors.Error: value must be a string or regular expression
```

**How it was corrected:**

```python
# After correction
import re
expect(home_page.page).to_have_title(re.compile(r"EventHub|Event", re.IGNORECASE))
```

**Root cause:**  
AI assumed the method accepted any callable (like Python's `filter()` does). It did not check the Playwright Python API signature first.

**Lesson:**  
Always verify Playwright Python assertion signatures. The Python API is not a 1:1 match with the TypeScript one.

---

## 3. AI WAS WRONG — Wrong Python Version Pinning

**What happened:**  
AI pinned package versions in `requirements.txt` designed for Python 3.11:

```
# AI-generated (WRONG for Python 3.14)
playwright==1.49.1
Pillow==11.0.0
```

**Error produced:**
```
RequiredDependencyException: The headers or library files could not be found for zlib,
a required dependency when compiling Pillow from source.

Pillow 11.0.0 does not support Python 3.14 and does not provide prebuilt Windows binaries.

Building wheel for greenlet (pyproject.toml) did not run successfully.
```

**How it was corrected:**

```
# After correction — flexible pins that resolve for Python 3.14
pytest>=9.0
playwright>=1.60
allure-pytest>=2.13
axe-playwright-python>=0.1.3
python-dotenv>=1.0
```

`Pillow` was removed entirely — visual regression uses Playwright's built-in `to_have_screenshot()` which does not need Pillow.

**Root cause:**  
AI assumed the Python version was 3.11/3.12. The machine runs Python 3.14, which many packages did not yet have wheels for at the time of the pinned versions.

**Lesson:**  
Never hard-pin patch versions without knowing the target Python version. Use `>=` with a floor version.

---

## 4. AI HELPED — `to_have_url` with Lambda (TC-06)

**What AI did:**  
For TC-06, AI correctly used a lambda to check whether the URL contains "cart" or "dashboard" after booking:

```python
expect(auth_page).to_have_url(lambda url: "cart" in url or "dashboard" in url, timeout=10_000)
```

**Note:** This is correct because `to_have_url` **does** accept a callable in Playwright Python, unlike `to_have_title`. AI correctly distinguished the two. ✅

---

## 5. AI HELPED — Network Mocking Helper

**What AI did:**  
Generated `mock_api_response()` in `utils/helpers.py` that uses Playwright's `page.route()` to intercept and return fake JSON:

```python
def mock_api_response(page: Page, url_pattern: str, json_body: dict, status: int = 200) -> None:
    page.route(url_pattern, lambda route: route.fulfill(
        status=status,
        content_type="application/json",
        body=str(json_body).replace("'", '"'),
    ))
```

**What was changed:**  
The `body` serialisation using `.replace("'", '"')` is fragile — it breaks on strings containing apostrophes. The correct approach uses `json.dumps`:

```python
# Corrected version
import json
def mock_api_response(page: Page, url_pattern: str, json_body: dict, status: int = 200) -> None:
    page.route(url_pattern, lambda route: route.fulfill(
        status=status,
        content_type="application/json",
        body=json.dumps(json_body),
    ))
```

**Root cause:**  
AI took a shortcut with string replacement instead of using the standard `json` module.

---

## 6. AI WAS WRONG — `playwright-cli` Package Name

**What happened:**  
AI initially added `"playwright-cli": "latest"` to `package.json`. This is the deprecated stub package — it has no executable, just a README saying to use `@playwright/cli` instead.

**Error produced:**
```
npm error could not determine executable to run
```

**How it was corrected:**  
Added `"@playwright/cli": "latest"` and invoked it directly:
```bash
node node_modules/@playwright/cli/playwright-cli.js install
```

**Root cause:**  
AI's training data included references to the old `playwright-cli` package name without knowing it was deprecated in favour of `@playwright/cli`.

---

## 7. AI HELPED — Allure Attachment Hook

**What AI did:**  
Correctly structured the `pytest_runtest_makereport` hookimpl in `conftest.py` to attach a screenshot to every test result in Allure:

```python
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        page = item.funcargs.get("page") or item.funcargs.get("auth_page")
        if page is not None:
            screenshot = page.screenshot(full_page=True)
            allure.attach(screenshot, name=f"screenshot-{item.name}",
                          attachment_type=allure.attachment_type.PNG)
```

**What was changed:**  
Added a `try/except` around `page.screenshot()` because the page can already be closed if the test failed hard (e.g., navigation exception). Without the guard, the hook itself would raise and suppress the real failure.

---

## 8. AI HELPED — axe-playwright-python Integration

**What AI did:**  
Correctly used the `axe_playwright_python` API and filtered violations by severity:

```python
results = AXE.run(page)
violations = [v for v in results.violations if v.get("impact") in CRITICAL_SEVERITIES]
```

**Value delivered:**  
Accessibility testing that only fails on critical/serious issues (not minor ones) is production-appropriate. AI chose the right threshold without being asked.

---

## Summary Table

| # | Area | AI correct? | Action taken |
|---|------|-------------|--------------|
| 1 | Framework scaffold | Yes | Kept as-is |
| 2 | `to_have_title` lambda | **No** | Fixed to `re.compile()` |
| 3 | Python 3.14 version pins | **No** | Switched to `>=` pins, removed Pillow |
| 4 | `to_have_url` lambda | Yes | Kept as-is |
| 5 | Network mock body serialisation | **Partially** | Fixed `str.replace` → `json.dumps` |
| 6 | `playwright-cli` package name | **No** | Switched to `@playwright/cli` |
| 7 | Allure screenshot hook | Mostly | Added `try/except` guard |
| 8 | axe severity filtering | Yes | Kept as-is |
