# RepoMind

An evidence-grounded AI agent that investigates bugs in a Python repository,
proposes a patch and verifies it with tests.

**Rule:** the model proposes; ordinary code checks.

## Plan

0. Test bed: demo app with planted bugs
1. Find: repository scan and search
2. Diagnose: LLM answer with checked citations
3. Sandbox: run tests in Docker
4. Fix: reproduce, patch, verify, report
5. Improve search
6. API and web UI
