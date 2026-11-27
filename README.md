# omop-etl-docs

ETL documentation of the ULSM OMOP CDM (pipeline `omop_cdm_ohdsi`), published with GitHub Pages.

- `docs/` - MkDocs sources. `docs/cdm/*` and `docs/vocabulary-jobs.md` are generated; the other pages are hand-written.
- `tools/gen_pages.py` - builds the generated pages from a lypto docs IR (`build_docs_ir`). It emits docstrings, source
  tables and column mappings only, never job source code. The IR itself is NOT stored here (it embeds job source).
- Build: `mkdocs build --strict` with `mkdocs-material`; the built site lives on branch `gh-pages`.
