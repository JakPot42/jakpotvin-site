# DOIs on every text, and three new texts: design

Decided by Jak in chat on 28 November 2026, from two lists another Claude drafted for him (pasted).

## Why

Jak's seven works now have DOIs on Zenodo (CC BY 4.0, each with his ORCID iD in its metadata). He wants each work
on jakpotvin.com with its DOI link and its PDF, findable by scholarly search engines and research tools (Google
Scholar, OpenAlex, Semantic Scholar), so that all seven sit under one name.

## The seven works

| DOI (10.5281/zenodo.) | Work | Where on the site |
|---|---|---|
| 24606165 | Offshoring the Mind | War, strategy and defense room (already there) |
| 24606185 | Measuring Siege Mentality in AI Systems | Research (already there) |
| 24606195 | Measuring Cognitive Hollowing | Research (already there) |
| 24606204 | Labeling Claims by Kind of Support | Research (already there) |
| 24636208 | Universal Inquiry, framework and test plan, version 0.4 | Research, first; also listed in the Philosophy and religion room |
| 24636337 | After Necessity | The future room |
| 24636563 | What Is Memory For? | Psychology room |

## Decisions (Jak's)

- Each work: a web page in the site's style plus its PDF, as for the first four. The three new pages are rebuilt
  from their PDFs and checked word by word.
- The site's PDFs become the exact Zenodo files (checked by MD5 against Zenodo's records). The four existing pages
  change only where the Zenodo PDFs changed: a DOI line under the ORCID line, and DOI links in the suggested
  citation and in the references to his other works.
- Universal Inquiry lives in Research and is listed in the Philosophy room too: one page, two ways in.
- Every page carries its DOI link, its PDF, its suggested citation and Google Scholar's meta tags.

## Claude's calls

- Every Zenodo PDF already prints the title, the author, the ORCID iD, the DOI, a version and date line, the
  abstract, keywords and a suggested citation. The page repeats the PDF word for word, so it shows all of these
  as text; nothing is added around them except the DOI line, which comes from the source's header.
- Head tags: citation_title, citation_author, citation_publication_date (YYYY/MM/DD, Zenodo's publication date),
  citation_pdf_url (the site's own copy, absolute address), plus citation_doi, so Google Scholar can join the site
  copy and the Zenodo copy as versions of one work. The JSON-LD Article gains sameAs (the DOI link).
- The Papers list gains a DOI link beside each paper's PDF link.
- Source format: two optional header keys, `doi` (the bare DOI) and `also` (one more room to list the text in).
- Addresses from titles: research/universal-inquiry/, essays/after-necessity/, essays/what-is-memory-for/. The
  memory PDF is served as what-is-memory-for.pdf (Zenodo's name is memory-v1.0-published.pdf; same bytes).
- tools/check_text.py joins a PDF's pages with a space before applying allows, so an allowed difference can cross
  a page break (the siege paper's "meth- ods" now falls across one).

## Not in this change

ORCID (done in DataCite Commons on 28 Nov: seven public works), PhilPapers (Jak makes the account first), Bing
Webmaster Tools (after the push), Google Scholar and Semantic Scholar profiles (need the papers indexed first).
