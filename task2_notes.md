# Task 2 Notes - LlamaMario

Target: https://github.com/Kyler-Hix0n/TheCS456Crew (`Mini_Group_Project_2/`)

## Test Case 1: No Login Rate Limiting / Reusable CSRF Token
- File: `auth.py` (`login`)
- Issue: `POST /login` has no rate limit, account lockout, or delay after failed logins, and it does not rotate the CSRF token when a login fails.
- Test (`task2_tests.py`): Grabbed one `csrf_token` from `GET /login`, sent 10 wrong guesses for `user1` (all returned `401`), then logged in on attempt 11 (`302` to `/`).
- Fix idea: Track failed logins per username/IP (e.g., return `429` or lock temporarily after 5 failures) and rotate the CSRF token after a failed login.

## Test Case 2: Missing Clickjacking/Security Headers & 8-Hour Persistent Cookie
- Files: `sessions.py` (`_save_cookie`), `app.py`
- Issue:
  - Responses do not include `X-Frame-Options`, `Content-Security-Policy` (`frame-ancestors`), or `X-Content-Type-Options`. Pages like `/admin/sessions` can be embedded in an `<iframe>` (`clickjacking_poc.html`).
  - `_save_cookie()` sets `Max-Age=28800` (writes cookie to disk for 8 hours instead of clearing when the browser closes) and omits `Secure` by default.
- Test (`task2_tests.py`): Checked headers on `GET /` and `GET /admin/sessions`.
- Fix idea: Add `X-Frame-Options: DENY` and `X-Content-Type-Options: nosniff` in `_save_cookie()`, and drop `max_age` so the cookie clears when the browser closes.
