#!/usr/bin/env python3
"""
Traceability, Directional Coverage, Ambiguity & Mermaid Syntax Checker
for BA Copilot Pro v2.2 (Hardened).

Scans one Markdown file or a directory of Markdown spec files to detect:
  1. Duplicate ID declarations (OBJ, REQ, FR, NFR, BR, US, AC, EVAL, UAT, CR, RISK, ASM)
     while correctly distinguishing Canonical Declaration tables (including UAT-ID, FR-ID,
     Delta ID, NFR Constraints) from Cross-Reference / RTM / Benefit-Realization / Decision /
     State tables.
  2. Broken references (referenced IDs never declared anywhere in the target set).
  3. Strict Directional Downstream Coverage (ignores casual PROSE / ASM / RISK / Benefit
     Realization mentions, and requires real downstream IDs on RTM rows — never TBD):
     - OBJ -> must be referenced in FR, REQ, BR, US, AC, EVAL, UAT, GHERKIN (or valid RTM row)
     - FR / REQ -> must be referenced in BR, US, AC, NFR, EVAL, UAT, GHERKIN (or valid RTM row)
     - BR -> must be referenced in US, AC, EVAL, UAT, GHERKIN, DECISION_TABLE, STATE_MATRIX (or valid RTM row)
     - NFR / EVAL -> must be referenced in AC, UAT, GHERKIN (or valid RTM row)
  4. Per-Story User Story -> AC coverage (scoped by heading level; checks all US IDs on
     Feature lines; rejects empty Feature blocks and TBD RTM rows).
  5. Unmeasured vague terms (excludes -> arrows; checks blockquotes; separates security
     controls from numeric performance thresholds).
  6. Mermaid syntax hazards (HTML tags, literal \\n, unquoted special/non-ASCII chars in
     rect/diamond/round nodes while allowing valid quoted cylinder/subroutine shapes, and
     LHS + RHS non-ASCII node IDs).

Pure Python standard library (zero external dependencies).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Set, Tuple

ID_PREFIXES = ("OBJ", "REQ", "FR", "NFR", "BR", "US", "AC", "EVAL", "UAT", "CR", "RISK", "ASM")
# Supports optional alphanumeric domain tag (2-10 chars, e.g., FR-BILLING-001) and lowercase slice suffix (US-001a)
ID_CORE = r"(?:" + "|".join(ID_PREFIXES) + r")-(?:[A-Z0-9]{2,10}-)?\d{2,4}[a-z]?"
ID_PATTERN = re.compile(r"\b(" + ID_CORE + r")\b")

# Declarations outside fenced code blocks (ID must lead the heading or bullet — never casual middle mentions)
HEADING_DECL_PATTERN = re.compile(
    r"^\s*#{1,6}\s+"
    r"(?:\d+(?:\.\d+)*\.?\s+)?"
    r"(?:(?:User\s+Story|Story|Objective|Requirement|Rule|Scenario)\s+)?"
    r"(?:\*\*)?`?\[?(?P<id>" + ID_CORE + r")\]?`?(?:\*\*)?(?:\s*[:—–\-]|\s|$)"
)
BULLET_DECL_PATTERN = re.compile(
    r"^\s*[-*+]\s+(?:"
    r"\*\*`?\[(?P<id1>" + ID_CORE + r")\]`?(?:[^\n]{0,140}\*\*|\s*[:—–\-])"
    r"|\*\*`?(?P<id2>" + ID_CORE + r")`?\*\*\s*[:—–\-]"
    r"|\*\*`?(?P<id3>" + ID_CORE + r")`?\s*[:—–\-]"
    r"|`?\[(?P<id4>" + ID_CORE + r")\]`?(?:\s*[:—–\-]|\s+[A-Z])"
    r"|(?P<id5>" + ID_CORE + r")(?:\s*[:—–]|\s+-\s+)"
    r")"
)
TABLE_FIRST_COL_PATTERN = re.compile(
    r"^\s*\|\s*[^|\n]{0,60}?`?\[?(?P<id>" + ID_CORE + r")\]?`?[^|\n]{0,30}\|\s*"
)
TABLE_SEP_PATTERN = re.compile(r"^\s*\|[\s:\-|]+\|\s*$")

# Declarations inside fenced Gherkin code blocks
GHERKIN_DECL_PATTERN = re.compile(
    r"^\s*Scenario(?: Outline)?:\s*\[?(?P<id>" + ID_CORE + r")\]?"
)

# Section headings indicating table roles
BENEFIT_SECTION_HINTS = re.compile(r"(benefit realization|post-launch)", re.IGNORECASE)
RTM_SECTION_HINTS = re.compile(r"(traceability matrix|\brtm\b)", re.IGNORECASE)
DECISION_SECTION_HINTS = re.compile(
    r"(decision table|routing decision|routing table|routing matrix)", re.IGNORECASE
)
STATE_SECTION_HINTS = re.compile(
    r"(state transition|state matrix|lifecycle matrix|state machine)", re.IGNORECASE
)
REF_SECTION_HINTS = re.compile(
    r"(prioritization|moscow|raci|sign-off|blocking decisions|blocking sign-off)",
    re.IGNORECASE,
)

# Table column-1 headers
NON_DECL_COL1_HEADERS = re.compile(
    r"^(objective|business objective|requirement|user story|story|from state|current state|priority|rank|#|stage|role|stakeholder|activity|severity|type|error type)\b",
    re.IGNORECASE,
)
DECL_COL1_HEADERS = re.compile(
    r"^(id|delta id|req[- ]?id|fr[- ]?id|br[- ]?id|nfr[- ]?id|obj[- ]?id|us[- ]?id|ac[- ]?id|uat[- ]?id|eval[- ]?id|cr[- ]?id|risk[- ]?id|asm[- ]?id)\b",
    re.IGNORECASE,
)

# Strict allowed downstream coverage contexts per upstream prefix
ALLOWED_DOWNSTREAM: Dict[str, Set[str]] = {
    "OBJ": {"FR", "REQ", "BR", "US", "AC", "EVAL", "UAT", "GHERKIN"},
    "FR": {"BR", "US", "AC", "NFR", "EVAL", "UAT", "GHERKIN"},
    "REQ": {"BR", "US", "AC", "NFR", "EVAL", "UAT", "GHERKIN"},
    "BR": {"US", "AC", "EVAL", "UAT", "GHERKIN", "DECISION_TABLE", "STATE_MATRIX"},
    "NFR": {"AC", "UAT", "GHERKIN"},
    "EVAL": {"AC", "UAT", "GHERKIN"},
}

VAGUE_PATTERNS = [
    re.compile(
        r"\b(quickly|fast|easy|easily|efficient|efficiently|user-friendly|properly|"
        r"seamless|seamlessly|robust|secure|scalable|reliable|real-time|realtime|optimal)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(nhanh chóng|thân thiện với người dùng|dễ dàng|phù hợp|mượt mà|an toàn|ổn định|tối ưu|hiệu quả)\b",
        re.IGNORECASE,
    ),
]
SECURITY_VAGUE_TERMS = {"secure", "an toàn"}

# Quantitative measurable threshold detector (excludes bare '=', '->' arrows, and HTTP status codes)
NUMERIC_THRESHOLD_HINT = re.compile(
    r"("
    r"\d+(?:\.\d+)?\s*(%|ms|s\b|sec|seconds?|min|minutes?|h\b|hr|hours?|days?|months?|years?|"
    r"giây|phút|giờ|ngày|tháng|năm|VND|VNĐ|USD|\$|records?|requests?|TPS|QPS|lần|x\b)"
    r"|(?:<=|>=|<|>)\s*\$?\d"
    r"|\bP(?:50|90|95|99)\b"
    r"|\bWCAG\s+2\.\d"
    r"|\bRTO\b|\bRPO\b"
    r")",
    re.IGNORECASE,
)
# Security control threshold detector (ONLY excuses security vague terms like 'secure' / 'an toàn')
SECURITY_THRESHOLD_HINT = re.compile(
    r"\b(TLS\s+1\.\d|AES-256|SHA-256|RBAC|ABAC|IDOR|OAuth|OIDC|JWT|HMAC|PCI-DSS|HIPAA|GDPR|SOC\s*2|mTLS|HTTP\s+(?:401|403))\b",
    re.IGNORECASE,
)

# Mermaid safety regexes
MERMAID_HTML_TAG = re.compile(r"</?(br|b|i|u|span|div|strong|em)\b[^>]*>", re.IGNORECASE)
MERMAID_DIRECTIVE_PREFIX = re.compile(
    r"^(subgraph|end\b|classDef|class\s|style\s|linkStyle\s|click\s|direction\s|accTitle|accDescr)",
    re.IGNORECASE,
)
MERMAID_SUBGRAPH_UNQUOTED = re.compile(r"^subgraph\s+[A-Za-z0-9_]+\s*\[([^\[\]\"][^\[\]]*)\]", re.IGNORECASE)
MERMAID_EDGE_SPLIT = re.compile(
    r"\s*(?:<-->|-->|-.->|-\.[^>\-\n]*\.->|==>|---|--[^>\-\n]+-->|==[^=\-\n]+==>)\s*(?:\|[^|]*\|\s*)?|\s+&\s+"
)
MERMAID_QUOTED_SHAPES = re.compile(
    r'\[\("[^"]*"\)\]|\[\["[^"]*"\]\]|\{\{"[^"]*"\}\}|\[/"[^"]*"/\]|\[\\"[^"]*"\\\]|\[/"[^"]*"\\\]|\[\\"[^"]*"/\]|'
    r'\(\["[^"]*"\]\)|\(\(\("[^"]*"\)\)\)|\(\("[^"]*"\)\)|\["[^"]*"\]|\{"[^"]*"\}|\("[^"]*"\)'
)
MERMAID_SAFE_STADIUM = re.compile(r'\(\[[^()/:&"\x80-\uffff\]]*\]\)')
MERMAID_SAFE_CIRCLE = re.compile(r'\(\([^()/:&"\x80-\uffff)]*\)\)')
MERMAID_UNQUOTED_BRACKET = re.compile(
    r"\b[A-Za-z0-9_]+\s*(?:\[\[([^\[\]\"][^\[\]]*)\]\]|\{\{([^{}\"][^{}]*)\}\}|\[([^\[\]\"][^\[\]]*)\]|\{([^{}\"][^{}]*)\})"
)
MERMAID_UNQUOTED_ROUND = re.compile(r"^\s*[A-Za-z0-9_]+\s*\(([^\"].*)\)\s*$")
MERMAID_RISKY_LABEL_CHAR = re.compile(r"[()/:&]|[^\x00-\x7F]")
MERMAID_NON_ASCII_NODE_ID = re.compile(r"^\s*([^\s\[\{\(\-\>\|]*[^\x00-\x7F][^\s\[\{\(\-\>\|]*)[\[\{\(]")
FENCE_OPEN_PATTERN = re.compile(r"^(`{3,}|~{3,})(.*)$")


def extract_bullet_id(match: re.Match[str]) -> str:
    for key, val in match.groupdict().items():
        if key.startswith("id") and val:
            return val
    return ""


def collect_markdown_files(target: Path) -> List[Path]:
    if target.is_file():
        return [target]
    if target.is_dir():
        return sorted(p for p in target.rglob("*.md") if p.is_file())
    return []


def classify_table_header(header_line: str, heading_ctx: str) -> Tuple[bool, str]:
    """
    Determine whether a Markdown table is a canonical declaration table vs. a reference/matrix table.
    Returns (is_declaration_table, table_context_tag).
    """
    cells = [c.strip() for c in header_line.strip().strip("|").split("|")]
    col1 = cells[0].strip("*` ") if cells else ""

    # 1. Post-Launch Benefit Realization is always a reference monitoring table (never grants spec coverage)
    if BENEFIT_SECTION_HINTS.search(heading_ctx):
        return (False, "REF_TABLE")

    # 2. Explicit RTM / Traceability Matrix section is always an RTM reference table
    if RTM_SECTION_HINTS.search(heading_ctx):
        return (False, "RTM")

    is_decl_col1 = bool(DECL_COL1_HEADERS.match(col1))

    # 3. Decision / State tables (unless col 1 is explicitly a canonical ID declaration column)
    if not is_decl_col1 and DECISION_SECTION_HINTS.search(heading_ctx):
        return (False, "DECISION_TABLE")
    if not is_decl_col1 and STATE_SECTION_HINTS.search(heading_ctx):
        return (False, "STATE_MATRIX")

    # 4. Explicit NFR Constraints Matrix with `[NFR-###]` in col1 (English & localized headers)
    if (
        col1.lower() in ("dimension", "category", "constraint", "ràng buộc", "hạng mục", "tiêu chí")
        and len(cells) >= 2
        and re.search(r"NFR|Requirement|Mandatory|Constraint|Yêu cầu", cells[1], re.I)
    ):
        return (True, "DECL_TABLE")

    id_header_cols = sum(
        1 for c in cells if re.search(r"\b(" + "|".join(ID_PREFIXES) + r")\b", c)
    )

    # 5. Canonical declaration tables (ID, UAT-ID, FR-ID, BR-ID, Delta ID, etc.) take precedence
    #    over multi-reference columns (e.g. | FR-ID | Traces To (OBJ) | Linked BR/NFR |),
    #    except a headless RTM starting with OBJ-ID across 3+ ID columns.
    if is_decl_col1 and not (re.match(r"^obj[- ]?id\b", col1, re.I) and id_header_cols >= 3):
        return (True, "DECL_TABLE")

    # 6. Multi-column RTM / cross-reference matrices (e.g. Objective (OBJ) | Functional Req (FR) | ...)
    if id_header_cols >= 2:
        return (False, "RTM")

    if REF_SECTION_HINTS.search(heading_ctx) or NON_DECL_COL1_HEADERS.match(col1):
        return (False, "REF_TABLE")

    return (False, "REF_TABLE")


def inspect_mermaid_line(rel: str, lineno: int, line: str, diagram_type: str) -> List[Dict[str, object]]:
    issues: List[Dict[str, object]] = []
    stripped = line.strip()
    if not stripped or stripped.startswith("%%"):
        return issues

    if MERMAID_HTML_TAG.search(stripped):
        issues.append({"file": rel, "line": lineno, "kind": "html_tag", "excerpt": stripped[:110]})
    if "\\n" in stripped:
        issues.append({"file": rel, "line": lineno, "kind": "literal_newline", "excerpt": stripped[:110]})

    if diagram_type.startswith(("flowchart", "graph")):
        sg_m = MERMAID_SUBGRAPH_UNQUOTED.match(stripped)
        if sg_m and MERMAID_RISKY_LABEL_CHAR.search(sg_m.group(1)):
            issues.append(
                {
                    "file": rel,
                    "line": lineno,
                    "kind": "unquoted_special_or_non_ascii",
                    "excerpt": stripped[:110],
                }
            )
            return issues

    if diagram_type.startswith(("flowchart", "graph")) and not MERMAID_DIRECTIVE_PREFIX.match(stripped):
        segments = [seg.strip() for seg in MERMAID_EDGE_SPLIT.split(stripped) if seg.strip()]

        # Check every LHS & RHS node segment for non-ASCII node IDs
        for seg in segments:
            if MERMAID_NON_ASCII_NODE_ID.match(seg):
                issues.append(
                    {"file": rel, "line": lineno, "kind": "non_ascii_node_id", "excerpt": stripped[:110]}
                )
                break

        # Check unquoted node labels after stripping validly quoted shapes & safe stadium/circle shapes
        found_unquoted = False
        for seg in segments:
            cleaned = MERMAID_QUOTED_SHAPES.sub("", seg)
            cleaned = MERMAID_SAFE_STADIUM.sub("", cleaned)
            cleaned = MERMAID_SAFE_CIRCLE.sub("", cleaned)

            for m in MERMAID_UNQUOTED_BRACKET.finditer(cleaned):
                label = next((g for g in m.groups() if g is not None), "")
                if label and MERMAID_RISKY_LABEL_CHAR.search(label):
                    issues.append(
                        {
                            "file": rel,
                            "line": lineno,
                            "kind": "unquoted_special_or_non_ascii",
                            "excerpt": stripped[:110],
                        }
                    )
                    found_unquoted = True
                    break
            if found_unquoted:
                break

            rm = MERMAID_UNQUOTED_ROUND.match(cleaned)
            if rm:
                label = rm.group(1)
                if label and MERMAID_RISKY_LABEL_CHAR.search(label):
                    issues.append(
                        {
                            "file": rel,
                            "line": lineno,
                            "kind": "unquoted_special_or_non_ascii",
                            "excerpt": stripped[:110],
                        }
                    )
                    break

    return issues


def analyze_files(files: List[Path], root: Path) -> Dict[str, object]:
    declarations: Dict[str, List[Tuple[str, int]]] = defaultdict(list)
    references: Dict[str, List[Tuple[str, int]]] = defaultdict(list)
    downstream_refs: Dict[str, List[Tuple[str, int, str]]] = defaultdict(list)

    # Per-User-Story AC coverage tracking
    us_covered: Set[str] = set()
    vague_findings: List[Dict[str, object]] = []
    mermaid_issues: List[Dict[str, object]] = []

    for fpath in files:
        rel = str(fpath.relative_to(root)) if fpath != root else fpath.name
        raw_lines = fpath.read_text(encoding="utf-8", errors="replace").splitlines()

        in_fence = False
        fence_char = ""
        fence_len = 0
        fence_lang = ""
        mermaid_diagram_type = ""
        current_heading = ""
        current_heading_level = 0
        active_us_id: str | None = None
        active_us_level = 0
        active_gherkin_feature_us_ids: List[str] = []
        active_scenario_id: str | None = None

        in_table = False
        table_is_decl = False
        table_ctx = "PROSE"

        total_lines = len(raw_lines)
        for idx, line in enumerate(raw_lines):
            lineno = idx + 1
            stripped = line.strip()

            # Track fenced code blocks (supports 3+ backticks or tildes cleanly)
            fm_open = FENCE_OPEN_PATTERN.match(stripped)
            if fm_open:
                marker = fm_open.group(1)
                rest = fm_open.group(2).strip()
                if not in_fence:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                    fence_lang = rest.lower()
                    mermaid_diagram_type = ""
                    active_gherkin_feature_us_ids = []
                    active_scenario_id = None
                    in_table = False
                    continue
                if marker[0] == fence_char and len(marker) >= fence_len and not rest:
                    in_fence = False
                    fence_char = ""
                    fence_len = 0
                    fence_lang = ""
                    mermaid_diagram_type = ""
                    active_gherkin_feature_us_ids = []
                    active_scenario_id = None
                    continue

            if in_fence and fence_lang == "mermaid":
                if not mermaid_diagram_type and stripped and not stripped.startswith("%%"):
                    mermaid_diagram_type = stripped.split()[0].lower()
                else:
                    mermaid_issues.extend(inspect_mermaid_line(rel, lineno, line, mermaid_diagram_type))
                continue

            declared_on_line: Set[str] = set()
            line_decl_prefix = ""

            if in_fence:
                if fence_lang == "gherkin":
                    if stripped.startswith("Feature:"):
                        active_gherkin_feature_us_ids = [
                            m.group(1)
                            for m in ID_PATTERN.finditer(stripped)
                            if m.group(1).startswith("US-")
                        ]
                    gm = GHERKIN_DECL_PATTERN.match(line)
                    if gm:
                        cid = gm.group("id")
                        declared_on_line.add(cid)
                        line_decl_prefix = cid.split("-")[0]
                        declarations[cid].append((rel, lineno))
                        active_scenario_id = cid
                        # Mark active US as covered ONLY when an actual Scenario [AC-###] exists
                        if line_decl_prefix == "AC":
                            if active_gherkin_feature_us_ids:
                                us_covered.update(active_gherkin_feature_us_ids)
                            elif active_us_id:
                                us_covered.add(active_us_id)
            else:
                # Track Markdown headings & heading-level US scope
                if stripped.startswith("#"):
                    lvl = len(stripped) - len(stripped.lstrip("#"))
                    current_heading = stripped.lstrip("#").strip()
                    current_heading_level = lvl
                    in_table = False
                    hm = HEADING_DECL_PATTERN.match(line)
                    if hm:
                        cid = hm.group("id")
                        declared_on_line.add(cid)
                        line_decl_prefix = cid.split("-")[0]
                        declarations[cid].append((rel, lineno))
                        if line_decl_prefix == "US":
                            active_us_id = cid
                            active_us_level = lvl
                        elif active_us_id is not None and lvl <= active_us_level:
                            active_us_id = None
                            active_us_level = 0
                    elif active_us_id is not None and lvl <= active_us_level:
                        # Sibling or higher-level non-US section resets active story scope
                        active_us_id = None
                        active_us_level = 0
                # Track Markdown tables via lookahead for separator row
                elif stripped.startswith("|") and idx + 1 < total_lines and TABLE_SEP_PATTERN.match(raw_lines[idx + 1]):
                    in_table = True
                    table_is_decl, table_ctx = classify_table_header(line, current_heading)
                elif stripped.startswith("|") and TABLE_SEP_PATTERN.match(line):
                    pass
                elif stripped.startswith("|") and in_table:
                    if table_is_decl:
                        tm = TABLE_FIRST_COL_PATTERN.match(line)
                        if tm:
                            cid = tm.group("id")
                            declared_on_line.add(cid)
                            line_decl_prefix = cid.split("-")[0]
                            declarations[cid].append((rel, lineno))
                            if line_decl_prefix == "US":
                                active_us_id = cid
                                active_us_level = current_heading_level if current_heading_level > 0 else 1
                else:
                    in_table = False
                    bm = BULLET_DECL_PATTERN.match(line)
                    if bm:
                        cid = extract_bullet_id(bm)
                        if cid:
                            declared_on_line.add(cid)
                            line_decl_prefix = cid.split("-")[0]
                            declarations[cid].append((rel, lineno))
                            if line_decl_prefix == "US":
                                active_us_id = cid
                                active_us_level = current_heading_level if current_heading_level > 0 else 1

            # Collect references (outside non-gherkin code fences)
            if not in_fence or fence_lang == "gherkin":
                if in_fence and fence_lang == "gherkin":
                    # Only lines inside an actual Scenario grant Gherkin downstream coverage (blocks empty Feature bypass)
                    ctx_prefix = "GHERKIN" if active_scenario_id is not None else "PROSE"
                elif line_decl_prefix:
                    ctx_prefix = line_decl_prefix
                elif in_table:
                    ctx_prefix = table_ctx
                else:
                    ctx_prefix = "PROSE"

                line_ids = [m.group(1) for m in ID_PATTERN.finditer(line)]
                row_prefixes = {i.split("-")[0] for i in line_ids} if ctx_prefix == "RTM" else set()

                for found_id in line_ids:
                    if found_id not in declared_on_line:
                        references[found_id].append((rel, lineno))
                        src_prefix = found_id.split("-")[0]
                        allowed = ALLOWED_DOWNSTREAM.get(src_prefix)

                        if ctx_prefix == "RTM":
                            # RTM row grants coverage ONLY if a concrete allowed downstream ID exists on the SAME row
                            if allowed is not None and (row_prefixes & allowed):
                                downstream_refs[found_id].append((rel, lineno, "RTM"))
                            if src_prefix == "US" and (row_prefixes & {"AC", "UAT"}):
                                us_covered.add(found_id)
                        else:
                            if allowed is not None and ctx_prefix in allowed:
                                downstream_refs[found_id].append((rel, lineno, ctx_prefix))
                            # Explicit US reference inside an AC scenario body/comment or UAT/AC declaration marks US covered
                            if src_prefix == "US" and (
                                (in_fence and fence_lang == "gherkin" and active_scenario_id is not None)
                                or ctx_prefix in ("AC", "UAT")
                            ):
                                us_covered.add(found_id)

            # Vague term lint (checks prose, tables, Gherkin, and blockquotes; skips headings & table headers)
            if (
                stripped
                and (not in_fence or fence_lang == "gherkin")
                and not (stripped.startswith("|") and idx + 1 < total_lines and TABLE_SEP_PATTERN.match(raw_lines[idx + 1]))
                and not stripped.startswith("#")
                and "zero vague" not in stripped.lower()
            ):
                has_numeric = bool(NUMERIC_THRESHOLD_HINT.search(stripped))
                has_security = bool(SECURITY_THRESHOLD_HINT.search(stripped))
                flagged_on_line = False
                for vpat in VAGUE_PATTERNS:
                    for vm in vpat.finditer(stripped):
                        term = vm.group(0)
                        term_lower = term.lower()
                        if has_numeric:
                            continue
                        if term_lower in SECURITY_VAGUE_TERMS and has_security:
                            continue
                        vague_findings.append(
                            {
                                "file": rel,
                                "line": lineno,
                                "term": term,
                                "excerpt": stripped[:110],
                            }
                        )
                        flagged_on_line = True
                        break
                    if flagged_on_line:
                        break

    duplicates = {
        cid: locs for cid, locs in sorted(declarations.items()) if len(locs) > 1
    }
    broken_refs = {
        cid: locs for cid, locs in sorted(references.items()) if cid not in declarations
    }

    # Strict directional coverage check across OBJ, FR, REQ, BR, NFR, EVAL
    orphans = {
        cid: locs
        for cid, locs in sorted(declarations.items())
        if cid.split("-")[0] in ALLOWED_DOWNSTREAM and cid not in downstream_refs
    }

    # Per-story AC coverage check
    uncovered_stories = {
        cid: locs
        for cid, locs in sorted(declarations.items())
        if cid.split("-")[0] == "US" and cid not in us_covered
    }

    counts_by_prefix: Dict[str, int] = defaultdict(int)
    for cid in declarations:
        counts_by_prefix[cid.split("-")[0]] += 1

    return {
        "files_scanned": [str(f.relative_to(root)) if f != root else f.name for f in files],
        "total_declared_ids": len(declarations),
        "counts_by_prefix": dict(sorted(counts_by_prefix.items())),
        "duplicates": duplicates,
        "broken_references": broken_refs,
        "orphan_upstream_ids": orphans,
        "uncovered_user_stories": uncovered_stories,
        "vague_terms": vague_findings,
        "mermaid_issues": mermaid_issues,
    }


def render_report(result: Dict[str, object]) -> str:
    lines: List[str] = []
    lines.append("=== BA Traceability, Coverage & Mermaid Quality Report (v2.2) ===")
    lines.append(f"Files scanned: {len(result['files_scanned'])}")
    lines.append(f"Declared IDs : {result['total_declared_ids']} -> {result['counts_by_prefix']}")
    lines.append("")

    dups: Dict[str, List[Tuple[str, int]]] = result["duplicates"]  # type: ignore[assignment]
    broken: Dict[str, List[Tuple[str, int]]] = result["broken_references"]  # type: ignore[assignment]
    orphans: Dict[str, List[Tuple[str, int]]] = result["orphan_upstream_ids"]  # type: ignore[assignment]
    uncovered_us: Dict[str, List[Tuple[str, int]]] = result["uncovered_user_stories"]  # type: ignore[assignment]
    vague: List[Dict[str, object]] = result["vague_terms"]  # type: ignore[assignment]
    mermaid: List[Dict[str, object]] = result["mermaid_issues"]  # type: ignore[assignment]

    if dups:
        lines.append(f"[ERROR] Duplicate ID declarations ({len(dups)}):")
        for cid, locs in dups.items():
            loc_str = ", ".join(f"{f}:{ln}" for f, ln in locs)
            lines.append(f"  - {cid} declared multiple times at: {loc_str}")
    else:
        lines.append("[PASS] Duplicate ID declarations: 0")

    if broken:
        lines.append(f"[ERROR] Broken / undeclared references ({len(broken)}):")
        for cid, locs in broken.items():
            loc_str = ", ".join(f"{f}:{ln}" for f, ln in locs)
            lines.append(f"  - {cid} referenced at {loc_str} but never declared")
    else:
        lines.append("[PASS] Broken / undeclared references: 0")

    if orphans:
        lines.append(f"[WARN] Upstream IDs without strict downstream coverage ({len(orphans)}):")
        for cid, locs in orphans.items():
            loc_str = ", ".join(f"{f}:{ln}" for f, ln in locs)
            lines.append(f"  - {cid} ({loc_str})")
    else:
        lines.append("[PASS] Strict directional coverage (OBJ/FR/REQ/BR/NFR/EVAL): 0 gaps")

    if uncovered_us:
        lines.append(f"[WARN] User Stories without Acceptance Criteria ({len(uncovered_us)}):")
        for cid, locs in uncovered_us.items():
            loc_str = ", ".join(f"{f}:{ln}" for f, ln in locs)
            lines.append(f"  - {cid} ({loc_str})")
    else:
        lines.append("[PASS] Per-Story AC coverage: 0 uncovered stories")

    if vague:
        lines.append(f"[WARN] Unmeasured vague terms ({len(vague)}):")
        for item in vague:
            lines.append(f"  - {item['file']}:{item['line']} '{item['term']}' -> {item['excerpt']}")
    else:
        lines.append("[PASS] Unmeasured vague terms: 0")

    if mermaid:
        lines.append(f"[WARN] Mermaid syntax hazards ({len(mermaid)}):")
        for item in mermaid:
            lines.append(f"  - {item['file']}:{item['line']} [{item['kind']}] -> {item['excerpt']}")
    else:
        lines.append("[PASS] Mermaid syntax safety: 0 hazards")

    return "\n".join(lines)


def main(argv: List[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="Verify BA directional traceability, per-story AC coverage, vague language, and Mermaid safety."
    )
    parser.add_argument("target", help="Markdown file or directory of Markdown spec files.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero on warnings (coverage gaps, vague terms, Mermaid hazards) as well as errors.",
    )
    parser.add_argument("--json", action="store_true", help="Output JSON instead of text report.")
    args = parser.parse_args(argv)

    target = Path(args.target).resolve()
    files = collect_markdown_files(target)
    if not files:
        print(f"Error: No Markdown files found at {target}", file=sys.stderr)
        return 2

    root = target if target.is_dir() else target.parent
    result = analyze_files(files, root)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(render_report(result))

    has_errors = bool(result["duplicates"] or result["broken_references"])
    has_warnings = bool(
        result["orphan_upstream_ids"]
        or result["uncovered_user_stories"]
        or result["vague_terms"]
        or result["mermaid_issues"]
    )
    if has_errors or (args.strict and has_warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
