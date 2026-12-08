"""Simple Task 2 security tests against LlamaMario's app (stdlib only).

Make sure LlamaMario's app is running at http://127.0.0.1:8000 first, then run:
    python task2_tests.py
"""
import http.cookiejar
import re
import urllib.error
import urllib.parse
import urllib.request

BASE = "http://127.0.0.1:8000"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    """Stop urllib from automatically following 302 redirects."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def make_client():
    """Create an HTTP client that stores cookies like a browser."""
    jar = http.cookiejar.CookieJar()
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar), NoRedirect)


def send(client, method, path, data=None):
    """Send an HTTP request and return (status_code, headers, body_text)."""
    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(BASE + path, data=body, method=method)
    try:
        resp = client.open(req)
        return resp.status, dict(resp.headers), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as err:
        return err.code, dict(err.headers), err.read().decode("utf-8", errors="replace")


def get_csrf(client, path):
    """Grab the hidden csrf_token value from an HTML page."""
    _, _, html = send(client, "GET", path)
    return re.search(r'name="csrf_token" value="([^"]+)"', html).group(1)


def test_login_bruteforce():
    """Test Case 1: POST /login has no rate limit and reuses the same CSRF token."""
    print("=== Test Case 1: Login Brute-Force (No Rate Limit / Reusable CSRF) ===")
    client = make_client()
    csrf = get_csrf(client, "/login")

    # Try 10 wrong passwords using the exact same session cookie and CSRF token
    statuses = []
    for i in range(10):
        status, _, _ = send(client, "POST", "/login", {
            "username": "user1",
            "password": f"wrong_guess_{i}",
            "csrf_token": csrf,
        })
        statuses.append(status)

    print("10 wrong password attempts returned:", statuses)

    # Attempt 11 with the real password still works with no lockout or 429
    status, headers, _ = send(client, "POST", "/login", {
        "username": "user1",
        "password": "user1-Pass!23",
        "csrf_token": csrf,
    })
    print("Attempt 11 (valid password) returned:", status, "-> Location:", headers.get("Location"))
    assert all(s == 401 for s in statuses) and status == 302


def test_headers_and_cookie():
    """Test Case 2: Missing clickjacking/security headers and persistent cookie."""
    print("\n=== Test Case 2: Missing Security Headers & Persistent Cookie ===")
    client = make_client()

    # Check the cookie set on the homepage
    _, home_headers, _ = send(client, "GET", "/")
    cookie = home_headers.get("Set-Cookie", "")
    print("Set-Cookie:", cookie)
    print("  Has Max-Age=28800 (persists on disk 8h):", "Max-Age=28800" in cookie)
    print("  Has Secure flag:", "Secure" in cookie)

    # Log in as admin and inspect response headers on /admin/sessions
    csrf = get_csrf(client, "/login")
    send(client, "POST", "/login", {
        "username": "admin",
        "password": "admin-Pass!23",
        "csrf_token": csrf,
    })
    _, admin_headers, _ = send(client, "GET", "/admin/sessions")
    lower = {k.lower(): v for k, v in admin_headers.items()}

    for h in ("x-frame-options", "content-security-policy", "x-content-type-options"):
        print(f"  Header '{h}':", lower.get(h, "MISSING"))


if __name__ == "__main__":
    test_login_bruteforce()
    test_headers_and_cookie()
