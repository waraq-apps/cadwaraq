# CADWaraq notice

CADWaraq is a modified version of CADCraft by storytold (https://github.com/storytold/cadcraft),
Apache-2.0/MIT, taken at commit 9b787dab517f27139aa1d961ef1019b0f87480b8.
Changes: name, icons, ArtCraft links and launcher page removed, Inter and IBM Plex Sans Arabic
embedded, About window, updater pointed at this fork.

- The original licences stay in force for the CADCraft code: [LICENSE-APACHE](LICENSE-APACHE),
  [LICENSE-MIT](LICENSE-MIT), [NOTICE](NOTICE) and [ATTRIBUTION.md](ATTRIBUTION.md).
- The ArtCraft name and marks were removed, as `docs/brand/LICENSE-brand.txt` requires of modified
  versions. CADWaraq is not made, sponsored or endorsed by the ArtCraft Team, and not affiliated
  with Autodesk, Inc.
- DWG reading and writing uses **acadrust** (MPL-2.0), unmodified. Its source:
  https://github.com/storytold/acadrust/tree/468b9d8e317755209020d5d3f2f1c8a76210c47f
- The app icon under `assets/app-icon/` is Waraq family artwork owned by the project owner. It
  replaces the upstream artwork that ATTRIBUTION.md lists under those paths.
- Fonts in `waraq/fonts-input/` (Inter, IBM Plex Sans Arabic) are under the SIL Open Font License;
  the licence texts are beside them.
- Internal names (crate names, `CADCRAFT_*` variables, DXF application data `CADCRAFT`) are
  unchanged, so drawings stay compatible with CADCraft.
