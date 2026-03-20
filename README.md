# Pytest Mocking Mastery: Dependency Isolation & Simulation 🎭

This repository demonstrates the pinnacle of Unit Testing: **Mocking**. By replacing real dependencies (Databases, APIs, Payment Gateways, File Systems) with "Fake" objects using `pytest-mock`, we ensure tests are fast, reliable, and cost-free.

## 📂 Test Scenarios

### Phase 1: Core Mocking Concepts (`test_mocking.py`)
*   **Level 1: Database Isolation (`test_get_user`)**
    *   **Goal:** Test logic without a DB connection.
    *   **Technique:** `mocker.patch`.
    *   **Logic:** Replaces the database query function with a mock that returns a fixed dictionary `{"id": 1, "name": "Mock User"}`.

*   **Level 2: API Interceptor (`test_api_call`)**
    *   **Goal:** Prevent HTTP requests during testing.
    *   **Technique:** Chained Mocking (`return_value.json.return_value`).
    *   **Logic:** Mocks `requests.get` to return a fake 200 OK response with a JSON payload, preventing network calls.

*   **Level 3: Disaster Simulation (`test_payment_fails`)**
    *   **Goal:** Verify Error Handling.
    *   **Technique:** `.side_effect = TimeoutError`.
    *   **Logic:** Forces a mock dependency to CRASH (raise an exception) to ensure the main application handles the failure correctly.

*   **Level 4: Call Verification (`test_email_sent`)**
    *   **Goal:** Verify side effects.
    *   **Technique:** `.assert_called_once_with`.
    *   **Logic:** Spies on a function to ensure it was called exactly one time with the specific arguments provided ("boss@company.com").

### Phase 2: Advanced Mocking Techniques (`test_mocking_bonus.py`)
*   **Bonus 1: The File System (`test_read_file`)**
    *   **Goal:** Mocking Context Managers (`with open`).
    *   **Technique:** `mocker.mock_open`.
    *   **Logic:** Simulates reading a file from disk without creating any actual file, verifying content retrieval.

*   **Bonus 2: Class Method Mocking (`test_class_mock`)**
    *   **Goal:** Mocking Instance Methods.
    *   **Technique:** `mocker.patch.object`.
    *   **Logic:** Isolates specific methods (`Database.connect`) inside a Class instance, returning a fake connection string instead of hitting a real DB.

*   **Bonus 3: Environment Variables (`test_env_var`)**
    *   **Goal:** Configuration Mocking.
    *   **Technique:** `mocker.patch.dict`.
    *   **Logic:** Temporarily injects fake API Keys into `os.environ` to test configuration loading logic safely.

## 🛠️ Tech Stack
*   **Language:** Python 3.x
*   **Framework:** `pytest`
*   **Plugin:** `pytest-mock`
*   **Library:** `requests`, `os`

---
*   [View My GitHub Profile](https://github.com/rupak8084)