# Contributing to BA Copilot Pro

Thank you for helping make **BA Copilot Pro** sharper, more portable, and more useful for the global Business Analysis & Product Engineering community!

---

## Ground Rules for Skill Contributions

1. **Write for Agents, Not Just Humans:** Everything inside `skills/` must be compact, imperative, and directly executable (Inputs → Grounding → Deterministic Output Contract → Completion Gate). Put long tutorials or prompt examples inside `docs/`, never inside `skills/`.
2. **Stay 100% Runtime-Agnostic:** Do NOT hardcode agent names (Antigravity, Claude, Cursor, etc.), personal file paths, or external local skills/MCPs as mandatory dependencies. Always provide a graceful fallback when optional tools/MCPs are absent.
3. **Preserve Zero-Dependency Scripts:** Python scripts in `skills/ba-copilot-pro/scripts/` MUST use only Python 3.8+ standard library modules (no `pip install` required) and use Unix `LF` (`\n`) line endings.
4. **No Untested Changes:** Every PR must pass the automated verification suite below.

---

## Local Verification Checklist (Run Before Opening a PR)

```bash
# 1. Run full unit & repository integrity suite (manifests, links, scripts, Mermaid safety, zero leaks)
python3 -B -m unittest discover -s tests -v

# 2. Verify strict traceability on bundled examples
python3 skills/ba-copilot-pro/scripts/check_traceability.py --strict skills/ba-copilot-pro/examples

# 3. Verify bash installer syntax (macOS/Linux/Git Bash)
bash -n install/install.sh
```

On Windows PowerShell:
```powershell
python -B -m unittest discover -s tests -v
.\install\install.ps1 -Project "$env:TEMP\ba-pr-test"
.\install\install.ps1 -Project "$env:TEMP\ba-pr-test" -Uninstall
```

---

## Proposing New Playbooks or Domain Modules

- If adding a new BA workflow, check whether it fits into an existing Playbook (`01`–`07`) before creating a new file to avoid context sprawl.
- Include at least one **RED–GREEN pressure scenario** in `evals/scenarios.md` proving that the new guidance measurably beats zero-shot frontier models (no "no-op" prose).
- If updating user-facing documentation, keep English (`README.md`, `docs/*.md`) as the primary source and update Vietnamese counterparts (`README.vi.md`, `docs/vi/*.md`) when possible (or open a translation note in the PR).
