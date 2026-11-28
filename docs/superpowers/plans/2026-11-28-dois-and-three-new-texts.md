# DOIs on every text, and three new texts: implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** every one of Jak's seven Zenodo works on jakpotvin.com as a page with its DOI link, its exact Zenodo PDF
and Google Scholar's tags; three of them new.

**Architecture:** texts/<slug>.md sources (texts.py format) gain optional `doi` and `also` header keys; build.py
writes the DOI line, the head tags and the list links; tools/check_text.py proves each page says what its PDF says.

**Tech Stack:** Python 3.14 standard library, pytest, headless Edge (tools/browser.py).

**Spec:** docs/superpowers/specs/2026-11-28-dois-and-three-new-texts-design.md

## Global Constraints

- No long dashes (U+2013, U+2014) in any site file or commit message; no 19xx/20xx tokens in commit messages.
- Commits by JaKPoT <250892531+JakPot42@users.noreply.github.com>, files staged by name, never --no-verify, with
  the trailer `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- Nothing about Jak's startup on the site. No push without Jak's "push".
- A page's words are its PDF's words: any difference sits in texts/<slug>.allow with a line saying why.
- The Zenodo PDFs are in the scratchpad (dl-zenodo-pdfs/<record id>/), MD5-checked; copy them, never edit them.

## Review Focus

1. A text with no `doi` (a future one) builds without a DOI line, DOI link or citation_doi tag.
2. `also` naming a room that does not exist stops the build with the file's name.
3. Universal Inquiry's room link from the Philosophy room goes to research/universal-inquiry/, not essays/.
4. citation_pdf_url is an absolute address that the built site serves (the PDF is beside the page).
5. A room with two essays (none yet) still lists both; the overlap tests cover every room that has a list.

## Task 1: allows across a page break (tools/check_text.py)

- Test (tests/test_check_text.py): pdf_words joins the pages with a space, so an allow whose OLD spans a page
  break applies. Then make it pass.

## Task 2: the format and the build

- texts.py: OPTIONAL = ("doi", "also"); header lines may use them once; tests in tests/test_texts.py.
- build.py: `also` must be a room anchor; ESSAYS lists a text in its place's room and in its `also` room; the room
  list links each text by its own folder; the text page writes `<p class="text-doi small">DOI: <a>...</a></p>`
  after the ORCID line when there is a DOI; page() head gets citation_title, citation_author,
  citation_publication_date, citation_pdf_url and citation_doi; JSON-LD sameAs the DOI link; Papers links
  "DOI: [https://doi.org/...](...)" after the PDF link. Tests in tests/test_build.py with a scratch texts folder.

## Task 3: the four existing texts on their Zenodo PDFs

- Copy the four Zenodo PDFs over texts/*.pdf; add `doi:` to each header; the DOI URLs the PDFs add go into the
  suggested citation and the references; siege .allow loses the two hyphen pairs that no longer occur.
- Test: tests/test_check_text.py's per-text word check passes for all four.

## Task 4: Universal Inquiry

- Read the whole PDF (text and page images, for emphasis and tables), write texts/universal-inquiry.md (place research, also s-philosophy), copy the PDF beside it as universal-inquiry.pdf, add a .allow only for differences pdftotext makes, and pass the word check with --order (tests/test_check_text.py picks the new source up by itself).

## Task 5: After Necessity

- Read the whole PDF (text and page images, for emphasis and tables), write texts/after-necessity.md (place s-future), copy the PDF beside it as after-necessity.pdf, add a .allow only for differences pdftotext makes, and pass the word check with --order (tests/test_check_text.py picks the new source up by itself).

## Task 6: What Is Memory For?

- Read the whole PDF (text and page images, for emphasis and tables), write texts/what-is-memory-for.md (place s-psychology), copy the PDF beside it as what-is-memory-for.pdf, add a .allow only for differences pdftotext makes, and pass the word check with --order (tests/test_check_text.py picks the new source up by itself).

## Task 7: tests, README, checks

- Tests that list the texts cover all seven (TEXT_PAGES, the browser PAGES, the room overlap counts).
- README: the two new header keys. Full suite, private-name scan over the folder and every new commit.
- Final review by a fresh reviewer, then one fix pass.
