# Chunking rules

## Heading detection

- ATX headings only: `#` through `######`
- Default **split level:** `2` (`##` sections become parts)
- **Preamble:** content before the first split-level heading → first part if non-empty

## Code fences

Lines inside fenced code blocks (``` or ~~~) are **not** treated as headings.

## Tables and lists

- Do not split mid-table — split boundaries align to heading lines only
- If a `##` section is huge (>600 lines), re-split source with `###` level

## Minimum size

- Empty sections after trim are skipped on split
- Prefer parts that stand alone as citations

## Front matter

- Parent front matter parsed once; **children get new front matter**
- Child files use the version 2 header in [`Persona/Artifact_Metadata_Standard.md`](../../../../Persona/Artifact_Metadata_Standard.md)

## Formats

| Format | Support |
|--------|---------|
| Markdown `.md` | Full chunking |
| PDF `.pdf` | Convert first with skill **pandoc** |
| Word `.docx` | Convert first |
| Word `.doc` | pandoc convert first |
| Plain `.txt` | Convert to `.md` with front matter |

## Thresholds

| Signal | Default |
|--------|---------|
| Navigate recommended | >800 lines or >40 KB body |
| Split recommended | >1200 lines or explicit request |

Run `stats` after every convert.
