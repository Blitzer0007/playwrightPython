# ABOUTME: Reusable test helpers — data generation, network interception, visual diff.
# ABOUTME: Keep this stateless so helpers work in any fixture scope.

import random
import string
from pathlib import Path
from playwright.sync_api import Page, Route


# ---------------------------------------------------------------------------
# Data generation
# ---------------------------------------------------------------------------

def random_email() -> str:
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"testuser_{suffix}@mailinator.com"


def random_password() -> str:
    return "Test@" + "".join(random.choices(string.digits, k=5))


# ---------------------------------------------------------------------------
# Network interception helpers
# ---------------------------------------------------------------------------

def block_third_party_requests(page: Page, base_domain: str) -> None:
    """Abort requests that go outside base_domain (ads, analytics, etc.)."""
    def _abort_external(route: Route) -> None:
        if base_domain not in route.request.url:
            route.abort()
        else:
            route.continue_()

    page.route("**/*", _abort_external)


def mock_api_response(page: Page, url_pattern: str, json_body: dict, status: int = 200) -> None:
    """Intercept a URL pattern and return a fake JSON response."""
    import json as _json
    body = _json.dumps(json_body)
    page.route(url_pattern, lambda route: route.fulfill(
        status=status,
        content_type="application/json",
        body=body,
    ))


# ---------------------------------------------------------------------------
# Visual baseline helpers
# ---------------------------------------------------------------------------

BASELINE_DIR = Path("reports/visual-baseline")


def save_baseline(page: Page, name: str) -> Path:
    BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    path = BASELINE_DIR / f"{name}.png"
    page.screenshot(path=str(path), full_page=True)
    return path


def baseline_exists(name: str) -> bool:
    return (BASELINE_DIR / f"{name}.png").exists()
