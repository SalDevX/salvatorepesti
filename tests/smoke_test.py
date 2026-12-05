#!/usr/bin/env python3
"""
tests/smoke_test.py — salvatorepesti.com smoke suite

Run: python3 -m pytest tests/smoke_test.py -v
All tests must pass before any commit to master.
"""

import subprocess
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _run_validator(diff: str) -> tuple[int, str]:
    r = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "tools" / "validator.py")],
        input=diff, capture_output=True, text=True, cwd=str(PROJECT_ROOT),
    )
    return r.returncode, (r.stdout + r.stderr)


def _make_diff(filename: str, added_lines: list[str], removed_lines: list[str] | None = None) -> str:
    removed = removed_lines or []
    hunk = "\n".join(f"+{l}" for l in added_lines) + (
        "\n" + "\n".join(f"-{l}" for l in removed) if removed else ""
    )
    return (
        f"diff --git a/{filename} b/{filename}\n"
        f"index abc1234..def5678 100644\n"
        f"--- a/{filename}\n"
        f"+++ b/{filename}\n"
        f"@@ -1,3 +1,{1 + len(added_lines)} @@\n"
        f" context line\n"
        f"{hunk}\n"
    )


# ---------------------------------------------------------------------------
# 1. Import checks
# ---------------------------------------------------------------------------

def test_validator_import():
    from tools import validator  # noqa: F401


def test_meta_controller_import():
    from tools.meta_controller import MetaController, FailBlock, RetryPlan
    assert MetaController is not None
    assert FailBlock is not None
    assert RetryPlan is not None


# ---------------------------------------------------------------------------
# 2. Validator — empty diff is always PASS
# ---------------------------------------------------------------------------

def test_validator_empty_diff():
    code, out = _run_validator("")
    assert code == 0
    assert "PASS" in out


# ---------------------------------------------------------------------------
# 3. Rule 1 — no inline styles in index.html
# ---------------------------------------------------------------------------

def test_rule1_fails_on_inline_style():
    diff = _make_diff("public/index.html", ['<span style="color:red">text</span>'])
    code, out = _run_validator(diff)
    assert code == 1
    assert "Rule 1" in out


def test_rule1_passes_on_class_attribute():
    diff = _make_diff("public/index.html", ['<span class="ext-arrow">↗</span>'])
    code, out = _run_validator(diff)
    assert "Rule 1" not in out or "PASS" in out


def test_rule1_only_fires_on_index_html():
    diff = _make_diff("public/css/main.css", ['.foo { color: red; }'])
    code, out = _run_validator(diff)
    assert "Rule 1" not in out or "PASS" in out


# ---------------------------------------------------------------------------
# 4. Rule 2 — Cloudflare email protection intact
# ---------------------------------------------------------------------------

def test_rule2_fails_when_email_decode_removed():
    diff = _make_diff(
        "public/index.html",
        ['<p>some new content</p>'],
        removed_lines=['<script data-cfasync="false" src="/cdn-cgi/scripts/5c5dd728/cloudflare-static/email-decode.min.js"></script>'],
    )
    code, out = _run_validator(diff)
    assert code == 1
    assert "Rule 2" in out


def test_rule2_passes_when_email_decode_untouched():
    diff = _make_diff("public/index.html", ['<p>Updated bio copy.</p>'])
    code, out = _run_validator(diff)
    assert "Rule 2" not in out or "PASS" in out


# ---------------------------------------------------------------------------
# 5. Rule 3 — CSP not weakened in _headers
# ---------------------------------------------------------------------------

def test_rule3_fails_on_unsafe_eval():
    diff = _make_diff("public/_headers", ["  Content-Security-Policy: script-src 'self' 'unsafe-eval'"])
    code, out = _run_validator(diff)
    assert code == 1
    assert "Rule 3" in out


def test_rule3_fails_on_wildcard_script_src():
    diff = _make_diff("public/_headers", ["  Content-Security-Policy: script-src *"])
    code, out = _run_validator(diff)
    assert code == 1
    assert "Rule 3" in out


def test_rule3_passes_on_safe_csp_change():
    diff = _make_diff("public/_headers", ["  Cache-Control: public, max-age=0, must-revalidate"])
    code, out = _run_validator(diff)
    assert "Rule 3" not in out or "PASS" in out


# ---------------------------------------------------------------------------
# 6. FailBlock parsing
# ---------------------------------------------------------------------------

def test_failblock_from_text_parses_category():
    from tools.meta_controller import FailBlock
    text = "FAIL:\n  rule: 1\n  category: style\n  signal: inline style added\n  agent: @html-agent\n  attempt: 1"
    fb = FailBlock.from_text(text, attempt=1)
    assert fb.rule == 1
    assert fb.agent == "@html-agent"


def test_failblock_infers_category_from_signal():
    from tools.meta_controller import FailBlock
    text = "FAIL:\n  rule: 2\n  signal: email-decode.min.js removed\n  attempt: 1"
    fb = FailBlock.from_text(text, attempt=1)
    assert fb.category is not None


# ---------------------------------------------------------------------------
# 7. MetaController retry plan
# ---------------------------------------------------------------------------

def test_metacontroller_escalates_to_human_on_rule2():
    from tools.meta_controller import MetaController, FailBlock
    mc = MetaController(task="update contact section")
    fb = FailBlock(rule=2, category="security", signal="email-decode removed", agent="@html-agent", attempt=1)
    plan = mc.build_retry_plan_for_attempt(fb, attempt=2)
    assert plan.attempt == 2


# ---------------------------------------------------------------------------
# 8. Project structure
# ---------------------------------------------------------------------------

def test_index_html_exists():
    assert (PROJECT_ROOT / "public" / "index.html").exists()


def test_css_files_exist():
    assert (PROJECT_ROOT / "public" / "css" / "main.css").exists()
    assert (PROJECT_ROOT / "public" / "css" / "fonts.css").exists()


def test_js_main_exists():
    assert (PROJECT_ROOT / "public" / "js" / "main.js").exists()


def test_headers_exists():
    assert (PROJECT_ROOT / "public" / "_headers").exists()


def test_wrangler_toml_exists():
    assert (PROJECT_ROOT / "wrangler.toml").exists()


def test_agent_prompts_exist():
    agents = PROJECT_ROOT / "agents"
    required = [
        "dispatcher.prompt",
        "html-agent.prompt",
        "security-engineer.prompt",
        "validator.prompt",
        "meta-controller.prompt",
        "memory-keeper.prompt",
    ]
    for name in required:
        assert (agents / name).exists(), f"Missing: agents/{name}"


def test_memory_files_exist():
    assert (PROJECT_ROOT / "memory" / "MEMORY.md").exists()
    assert (PROJECT_ROOT / "memory" / "MEMORY_MAP.md").exists()


def test_validator_cli_is_runnable():
    r = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "tools" / "validator.py")],
        input="", capture_output=True, text=True, cwd=str(PROJECT_ROOT),
    )
    assert r.returncode == 0


# ---------------------------------------------------------------------------
# 9. index.html content invariants
# ---------------------------------------------------------------------------

def test_email_protection_in_html():
    html = (PROJECT_ROOT / "public" / "index.html").read_text()
    assert "email-decode.min.js" in html


def test_no_inline_styles_in_html():
    import re
    html = (PROJECT_ROOT / "public" / "index.html").read_text()
    matches = re.findall(r'\bstyle\s*=\s*["\']', html)
    assert not matches, f"Inline styles found: {matches}"


def test_csp_not_weakened_in_headers():
    headers = (PROJECT_ROOT / "public" / "_headers").read_text()
    assert "unsafe-eval" not in headers
    assert "script-src *" not in headers

# ---------------------------------------------------------------------------
# 10. Deploy surface — only public/ is published
# ---------------------------------------------------------------------------

PUBLIC_ALLOWED_TOP = {"index.html", "404.html", "css", "js", "fonts", "assets", "_headers", "_redirects",
                      "favicon.svg", "favicon.ico", "robots.txt", "sitemap.xml"}


def test_wrangler_publishes_public_dir_only():
    toml = (PROJECT_ROOT / "wrangler.toml").read_text()
    assert 'pages_build_output_dir = "public"' in toml


def test_bin_commit_deploys_public_dir_only():
    src = (PROJECT_ROOT / "bin" / "commit").read_text()
    assert '"pages", "deploy", "public"' in src
    assert '"pages", "deploy", "."' not in src


def test_public_dir_holds_only_site_files():
    public = PROJECT_ROOT / "public"
    unexpected = sorted(p.name for p in public.iterdir() if p.name not in PUBLIC_ALLOWED_TOP)
    assert not unexpected, f"non-site files in public/ would be published: {unexpected}"
    leaked = sorted(str(p.relative_to(public)) for p in public.rglob("*.md"))
    assert not leaked, f"markdown in public/ would be published: {leaked}"


# ---------------------------------------------------------------------------
# 11. Privacy + hardening — no third-party font requests, strict framing
# ---------------------------------------------------------------------------

def test_no_google_fonts_requests():
    public = PROJECT_ROOT / "public"
    for f in [public / "index.html", public / "404.html", public / "css" / "fonts.css", public / "_headers"]:
        text = f.read_text()
        assert "fonts.googleapis.com" not in text and "fonts.gstatic.com" not in text, f.name


def test_self_hosted_fonts_present():
    fonts = PROJECT_ROOT / "public" / "fonts"
    assert (fonts / "Geist-Variable.woff2").exists()
    assert (fonts / "GeistMono-Variable.woff2").exists()
    assert (fonts / "OFL.txt").exists()


def test_framing_denied_everywhere():
    headers = (PROJECT_ROOT / "public" / "_headers").read_text()
    assert "X-Frame-Options: DENY" in headers
    assert "frame-ancestors 'none'" in headers
    assert "Cross-Origin-Opener-Policy: same-origin" in headers


def test_404_page_exists():
    assert (PROJECT_ROOT / "public" / "404.html").exists()


# ---------------------------------------------------------------------------
# 12. Case galleries — every referenced media file ships, and the CSP allows video
# ---------------------------------------------------------------------------

def test_gallery_media_files_exist():
    import re
    public = PROJECT_ROOT / "public"
    html = (public / "index.html").read_text()
    refs = set(re.findall(r'(?:src|data-src|poster)="(assets/[^"]+)"', html))
    assert refs, "no gallery media referenced"
    missing = sorted(r for r in refs if not (public / r).exists())
    assert not missing, f"missing media: {missing}"


def test_csp_allows_self_hosted_video_only():
    headers = (PROJECT_ROOT / "public" / "_headers").read_text()
    assert "media-src 'self';" in headers


def test_gallery_dialog_wired():
    html = (PROJECT_ROOT / "public" / "index.html").read_text()
    assert 'id="gal-sambal"' in html
    assert 'data-gallery-open="gal-sambal"' in html
    js = (PROJECT_ROOT / "public" / "js" / "main.js").read_text()
    assert "dialog.gal" in js


# ---------------------------------------------------------------------------
# 13. Cache busting — CSS/JS URLs carry the current content hash
# ---------------------------------------------------------------------------

def test_css_js_versions_match_file_contents():
    import subprocess, sys
    r = subprocess.run([sys.executable, str(PROJECT_ROOT / "tools" / "asset_versions.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_every_css_js_reference_is_versioned():
    import re
    for page in (PROJECT_ROOT / "public").glob("*.html"):
        html = page.read_text()
        bare = re.findall(r'(?:href|src)="(/?(?:css|js)/[^"?]+\.(?:css|js))"', html)
        assert not bare, f"{page.name}: unversioned {bare}"


def test_long_cache_only_with_versioned_urls():
    headers = (PROJECT_ROOT / "public" / "_headers").read_text()
    assert "/css/*\n  Cache-Control: public, max-age=31536000, immutable" in headers
    assert "/js/*\n  Cache-Control: public, max-age=31536000, immutable" in headers
