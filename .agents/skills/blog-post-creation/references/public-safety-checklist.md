# Public-safety checklist

Run this on the draft in Phase 7, and again at Phase 8 before handoff. Record the result in the session source log. A miss stays a miss until the owner waives it in the session or the sentence changes.

The body has to stand alone. A reader who never sees the source log still gets a complete post.

| Check | Pass condition |
|-------|----------------|
| Names | No internal project names, people, suppliers, part numbers, or business figures |
| Links | No GitHub link to a `Sisyphusmfg` repository other than `MFGDevOps_Pub` |
| Quotes from academic papers | A short quotation is allowed when the post body credits the author and the work |
| Quotes from any other source | 15 words or fewer, counted on whitespace inside the quotation, unless the source log records the owner's in-session waiver for that source |
| Stands alone | The draft does not say "see the source log", "in our repo", or "as decided in DECISIONS" |
| Status | The post is filed here only when the owner says it is ready, with `status: Active` on his word (BLOG-D-06, BLOG-D-11). A `status: Draft` post stops the build |
| AI-Assisted | `AI-Assisted: yes` when this skill drafted the post. Any other value fails the public build (BLOG-D-07) |
| Voice | Written in the owner's voice. Public-ready on the first draft |
| Preview | `node scripts/build-blog.mjs Workstreams/Blog/posts /tmp/blog` was run, or the source log says the preview did not run and why |

Word count: split the quoted span on whitespace. The count includes the title of a work when that title is inside the quotation marks.

## Handoff flags

The public pull request:

- Flag it as a publication (PUB-D-04). Open `Persona/DECISIONS.md` and cite the row you opened.
- Flag it `IRREVERSIBLE`. Reason: publishing is an external send. Risk: readers and the public git history keep the post after a revert.
- The owner merges it. The agent does not merge and does not enable auto-merge.
