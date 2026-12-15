# Healer Report

**Date:** _Fill in after running healer sessions_  
**Tool:** Playwright Test Agents — Healer

---

## Breakage 1: Changed Locator

**What was broken:**  
The `SUBMIT_BTN` locator in `LoginPage` was changed from `button[type='submit']` to `button.btn-primary` to simulate a CSS class change that often happens after a UI redesign.

**Broken test:** `tests/ui/test_login.py::test_valid_login`

**Healer's proposed fix:**  
_Paste the healer's output here_

**Verdict:** `correct` / `superficial` / `wrongly hid a defect`  
**Explanation:**  
_Was the fix a genuine semantic selector update or did it just find another element that happens to match?_

---

## Breakage 2: Synchronization Problem

**What was broken:**  
Removed the `wait_for_load_state("networkidle")` call in `EventsPage.navigate()` and replaced it with nothing — events load asynchronously so the locator is not yet in the DOM when the test tries to count them.

**Broken test:** `tests/ui/test_events.py::test_events_page_shows_listings`

**Healer's proposed fix:**  
_Paste the healer's output here_

**Verdict:** `correct` / `superficial` / `wrongly hid a defect`  
**Explanation:**  
_Did the healer add a proper wait, or did it add a `time.sleep()` hard wait? A hard wait is a superficial fix._

---

## Breakage 3: Genuine Functional Failure (Mocked API)

**What was broken:**  
`test_checkout_with_mocked_error_response` was set up to inject a 500 from the orders API. The UI was then changed (simulated) to silently ignore API errors and always show the confirmation screen.

**Broken test:** `tests/ui/test_checkout.py::test_checkout_with_mocked_error_response`

**Healer's proposed fix:**  
_Paste the healer's output here_

**Verdict:** `correct` / `superficial` / `wrongly hid a defect`  
**Explanation:**  
_If the healer changed the assertion to `assert checkout.is_order_confirmed()` to make the test green, that is "wrongly hid a real defect" — the application should not show success when the backend fails._

---

## Summary

| Breakage | Type | Healer Verdict |
|----------|------|---------------|
| Changed locator | Selector breakage | _Fill in_ |
| Missing wait | Sync problem | _Fill in_ |
| Mocked 500 error | Functional failure | _Fill in_ |
