"""tools/check_text.py: the check that a text's page says what its PDF says. Unit tests on small made-up pages, and the
check itself run on every text in texts/ (skipped where pdftotext is missing)."""
import os
import pathlib
import shutil
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import check_text  # noqa: E402

PDFTOTEXT = os.environ.get("PDFTOTEXT") or shutil.which("pdftotext") or check_text.GIT_PDFTOTEXT


def words(html, tmp_path):
    page = tmp_path / "index.html"
    page.write_text(html, encoding="utf-8")
    return check_text.page_words(page)


def test_page_words_leave_out_what_the_site_adds(tmp_path):
    got = words('<p>Menu</p><article class="text"><p data-added><a href="x">Research</a></p><h1>A title</h1>'
                '<p>One <strong>two</strong>, three.</p></article><footer>x</footer>', tmp_path)
    assert got == ["A", "title", "One", "two,", "three."]  # a mark adds no space; data-added and the outside are left out


def test_page_words_count_a_numbered_list_s_numbers(tmp_path):
    got = words('<article class="text"><ol start="3"><li>x</li><li>y</li></ol><ul><li>z</li></ul></article>', tmp_path)
    assert got == ["3.", "x", "4.", "y", "z"]  # the PDF prints the numbers; bullets it prints as marks the check drops


def test_order_problems_find_a_paragraph_out_of_sequence():
    whole = "a b c d e f".split()
    assert check_text.order_problems(["a b", "c d", "e f"], whole, []) == []
    assert check_text.order_problems(["c d", "a b"], whole, []) == ["out of order: 'a b'"]
    assert check_text.order_problems(["b a"], whole, []) == ["not one run in the PDF: 'b a'"]
    assert check_text.order_problems(["b a"], whole, ["b a"]) == []  # a known reading-order artifact, allowed by name


def test_allow_file_is_read_beside_the_source(tmp_path):
    src = tmp_path / "x.md"
    (tmp_path / "x.allow").write_text("# a real hyphen pdftotext joins\nselfdetermination=self-determination\n"
                                      "order: Anthropic (2026).\n", encoding="utf-8")
    assert check_text.read_allow(src) == ([("selfdetermination", "self-determination")], ["Anthropic (2026)."], [])


def test_an_allowed_difference_may_hold_an_equals_sign(tmp_path):  # pdftotext reads a table's "L = 0" as "L=0"
    src = tmp_path / "x.md"
    (tmp_path / "x.allow").write_text("# spacing pdftotext closes up\nMeasure L=0 => Measure L = 0\nKT05=KT-05\n",
                                      encoding="utf-8")
    assert check_text.read_allow(src) == ([("Measure L=0", "Measure L = 0"), ("KT05", "KT-05")], [], [])


def test_a_table_that_starts_its_own_page_keeps_its_header(tmp_path):  # its header's words were all on the page before
    src = tmp_path / "x.md"
    (tmp_path / "x.allow").write_text("# it starts at the top of page 5\nnew table: Part Templeton et al. (2024)\n",
                                      encoding="utf-8")
    pairs, order, starts = check_text.read_allow(src)
    assert (pairs, order, starts) == ([], [], ["Part Templeton et al. (2024)"])
    body = ("<table><thead><tr><th>Part</th><th>Status</th></tr></thead><tbody></tbody></table>"
            "<table><thead><tr><th><strong>Part</strong></th><th>Templeton et al. (2024)</th></tr></thead></table>")
    assert check_text.repeat_heads(body) == [["Part", "Status"], ["Part", "Templeton", "et", "al.", "(2024)"]]
    assert check_text.repeat_heads(body, starts) == [["Part", "Status"]]  # only a table that runs on can repeat


@pytest.mark.skipif(not pathlib.Path(PDFTOTEXT).exists() and not shutil.which("pdftotext"), reason="pdftotext not found")
@pytest.mark.parametrize("src", sorted((ROOT / "texts").glob("*.md")), ids=lambda p: p.stem)
def test_every_text_page_says_what_its_pdf_says(src):
    from test_build import run_build
    assert run_build().returncode == 0
    head = src.read_text(encoding="utf-8")
    folder = "research" if "\nplace: research\n" in head else "essays"
    page = ROOT / "site" / folder / src.stem / "index.html"
    r = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools" / "check_text.py"), str(src.with_suffix(".pdf")),
                        str(page), "--order"], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr  # the same words, every paragraph in the PDF's order
    assert "the same words" in r.stdout


def test_an_allowed_difference_can_cross_a_page_break(monkeypatch):
    # pdftotext output: a word split at the foot of page 1 ("meth-") and finished on page 2 under its running header
    out = "Title\nthe meth-\n1\n\fPotvin, Short\nods of x\n2\n\f"
    monkeypatch.setattr(check_text.subprocess, "run", lambda *a, **k: type("R", (), {"stdout": out.encode()})())
    got = check_text.pdf_words("x.pdf", "Short", "Kind", [("meth- ods", "methods")])
    assert got == ["Title", "the", "methods", "of", "x"]


def test_a_running_header_that_gives_only_the_version_is_dropped(monkeypatch):
    # Universal Inquiry's first page says "Framework and test plan, version 0.4, ..."; later pages' headers say
    # "Version 0.4, ..." only
    out = "Title\nOne.\n1\n\fPotvin, Short\nVersion 0.4, November 2026\nTwo.\n2\n\f"
    monkeypatch.setattr(check_text.subprocess, "run", lambda *a, **k: type("R", (), {"stdout": out.encode()})())
    got = check_text.pdf_words("x.pdf", "Short", "Framework and test plan, version 0.4, November 2026", [])
    assert got == ["Title", "One.", "Two."]


def test_a_figure_caption_is_its_own_block(tmp_path):
    got = words('<article class="text"><figure><img src="f.png" alt="x y"><figcaption>Figure 1: A.</figcaption></figure>'
                "<p>Next.</p></article>", tmp_path)
    assert got == ["Figure", "1:", "A.", "Next."]  # the caption counts; the alt text, not printed in the PDF, does not
    page = tmp_path / "index.html"
    assert check_text.blocks(page) == ["Figure 1: A.", "Next."]  # and its place in the order is checked


@pytest.mark.skipif(not pathlib.Path(PDFTOTEXT).exists() and not shutil.which("pdftotext"), reason="pdftotext not found")
def test_a_source_can_be_checked_before_it_is_built():  # the mode used while a text is being written
    src = ROOT / "texts" / "what-is-memory-for.md"
    got = check_text.page_words(src)
    assert got[got.index("ORCID:") + 2:got.index("ORCID:") + 4] == ["DOI:", "https://doi.org/10.5281/zenodo.24636563"]
    assert "DOI: https://doi.org/10.5281/zenodo.24636563" in check_text.blocks(src)
    r = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "tools" / "check_text.py"), str(src.with_suffix(".pdf")),
                        str(src), "--order"], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr
