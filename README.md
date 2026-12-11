# JABA - CS456 MP2.2 Audit (Target: LlamaMario)

Task 2 test scripts and barebones notes targeting LlamaMario (`https://github.com/Kyler-Hix0n/TheCS456Crew`, `Mini_Group_Project_2/`).

## Files
- `task2_tests.py` - Runs 2 Task 2 tests (login brute-force / reusable CSRF, missing security headers & persistent cookie).
- `clickjacking_poc.html` - Simple iframe PoC for `/admin/sessions`.
- `task2_notes.md` - Barebones notes for the 2 test cases and fix ideas.

## How to Run
1. Clone and start LlamaMario's app:
   ```bash
   git clone https://github.com/Kyler-Hix0n/TheCS456Crew.git
   cd TheCS456Crew/Mini_Group_Project_2
   python3 setup.py   # or py setup.py on Windows
   ```
2. In another terminal, run:
   ```bash
   python3 task2_tests.py   # or python task2_tests.py
   ```

## Reflection: How AI Was Used
* **Braden:** Used Gemini 4 Hydrogen to review LlamaMario's Part 1 codebase, write the Task 2 test script (`task2_tests.py`) and clickjacking PoC, and draft the Task 2 notes.
* **Alexa:** Used Codex to review and double-check the audit, test parameters, and payloads. 
* **Jackson:** 
* **Adrian:** Used Gemini Hydrogen to give me steps on how to test the requirements for Session Management Requirements.
