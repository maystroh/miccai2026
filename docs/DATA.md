# Data and rights

The code reads a local corpus of MICCAI 2026 papers and reviews. That corpus is not in this repo.

## Why it is not included

- **Papers.** MICCAI 2026 proceedings are published by Springer Nature (LNCS 16878 to 16896) under an
  exclusive license from the authors. The open-access versions on
  [papers.miccai.org](https://papers.miccai.org/miccai-2026/) are provided by the MICCAI Society
  [under an agreement with Springer](https://miccai.org/publications/miccai-open-access-reviews/), with no
  open license for redistribution. So we share no PDFs, no parsed Markdown and no database built from the
  full text.
- **Reviews.** The reviews, author feedback and meta-reviews are shown publicly on each paper's page,
  with no license for bulk redistribution, so they are not included either.
- **What is ours** (code, skills, curated vocabularies, discovery write-ups, counts and figures) is in
  this repo under the MIT License.
- **The website** ([maystroh.github.io/miccai2026](https://maystroh.github.io/miccai2026/)) shows paper
  metadata only: titles, authors, abstracts (the brain graph cuts them at 900 characters), MICCAI tags,
  decisions, our own extracted concepts and claims, and links to each paper's official page. No full text
  and no review text.

Everything below builds a private copy on your own machine, for your own research.

## Layout the code expects

```
Published_papers/
  deduplication_map.csv                 optional: paper_url, kept_modality, source_modality
  <modality>/                           e.g. MRI, CT-XRay, ultrasounds, Histology
    papers_links.csv                    title, paper_url, pdf_url, code_url, category, Body,
                                        Applications, Machine Learning, authors, abstract
    <NNNN-PaperXXXX>/                   one folder per paper, named from its paper_url
      paper.md                          the parsed full text
      metadata.json                     {"paper": {title, paper_url, pdf_url, code_url, authors,
                                        abstract, Body, Applications, "Machine Learning"}}
Published_reviews/
  <modality>/reviews.csv                one row per paper: paper_url, reviewer_<i>_strengths,
                                        reviewer_<i>_weaknesses, reviewer_<i>_rating (i = 1..5),
                                        author_feedback, meta_review, meta_final_decision
```

`authors` and the tag fields are strings separated by `;`. Only `metadata.json` is required per paper;
without `paper.md` the brain indexes the abstract only, and without `reviews.csv` it skips reviews.

The modality folder names are the "topics" of the brain. A paper may appear in several modalities via
`deduplication_map.csv`.

## Building it

1. **Paper list.** Each paper page at `https://papers.miccai.org/miccai-2026/<NNNN-PaperXXXX>.html` links
   its open-access PDF (`.../paper/<id>_paper.pdf`), code, tags and reviews. Collect the papers you need
   into `papers_links.csv` per modality.
2. **Full text.** Parse each PDF to `paper.md` with the [`parsepdf`](../.claude/skills/parsepdf/README.md)
   skill (LlamaParse, needs your own LlamaCloud key) or any PDF-to-Markdown tool. Keep `<!-- page N -->`
   markers if your parser can emit them; the discovery scripts use them for page numbers.
3. **Reviews.** Save each paper's reviews into `reviews.csv` for its modality.
4. **Build.** `python -m src.miccai_brain build` (see the [brain guide](../reports/miccai_brain/README.md#run)).

Download politely: one request at a time with a pause between, and keep the copy for your own work.

## Sharing results

Share what you derive (counts, concepts, gaps, ideas, short quotes with a link to the paper's DOI),
not the papers or reviews themselves. If you are an author or rights holder and see something here that
should not be, please open an issue.
