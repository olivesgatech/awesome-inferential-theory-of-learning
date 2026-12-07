# Contributing

This collection is organized around a question: **what changes in the inference state, and how could we tell?** A contribution can add a reading, improve an operator mapping, or propose a comparison that could challenge the position.

For a reading, provide a stable paper, publisher, or author link and one or two sentences explaining the specific connection. A useful annotation names an operation, a source of information, or a competing account. If a method learns a policy at training time, distinguish that from what the policy does at deployment. Link to code or data maintained by the authors when available.

Add or edit the entry in [data/papers.json](data/papers.json). Keep its stable ID when correcting metadata. Reserve paper reference numbers for the works actually numbered in the accepted paper; set `paper_ref` to `null` for a new recommendation. See the [catalog format](data/README.md). From the repository root, run:

```sh
python3 scripts/build_catalog.py
python3 scripts/validate.py
```

Commit the source change together with the regenerated [reading list](READING-LIST.md) and [bibliography](references.bib). The checks need Python 3.8 or newer, use only the standard library, and run without network access.

For an operator mapping, separate an observed event from the interpretation you give it. If two mappings fit, explain what additional observation would distinguish them. For a proposed experiment, state the baseline, budget, outcome, and one result that would count against the hypothesis. Contributions can also be suggested through a GitHub issue.
