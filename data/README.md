# Reading-list data

[Collection](../README.md) · [Annotated list](../READING-LIST.md) · [Contributor guide](../CONTRIBUTING.md)

[papers.json](papers.json) contains one record per reading. Each ID is also a stable anchor in the reading list and forms the BibTeX key `itl-<id>`.

| Field | Meaning |
| --- | --- |
| `id`, `topic` | Lowercase stable ID; one of the topic keys defined in the catalog builder. |
| `paper_ref` | Reference number in the accepted NeurIPS paper, or JSON `null` for further reading. |
| `title`, `authors`, `year`, `venue`, `kind`, `url` | Citation details for the linked version. Author names may use natural or “family, given” order; corporate authors retain their names. |
| `annotation` | Original explanation of how this work relates to ITL. |
| `arxiv`, `doi`, `isbn` | Identifiers when applicable. |
| `volume`, `issue`, `pages`, `publisher`, `edition` | Additional publication details when available. |
| `publication`, `version_note`, `project` | A separately identified publication of a linked preprint, an edition-specific note, or an author/lab project link. |

The bibliography describes the linked version. For example, a 2022 arXiv posting and a 2023 conference publication can both be correct: the preprint year stays in its BibTeX record, and the conference is labeled separately. Book records identify a specific edition or collection. The source for the companion paper’s own BibTeX entry is [paper.bib](../paper.bib).
