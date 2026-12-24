---
name: asd-ste100-writing
description: >-
  Optional technical-writing mode. Use only when the user explicitly asks for
  ASD-STE100, STE100, Simplified Technical English, or about 80 percent STE.
  Do not use it as the default voice for chat, email, indexes, decisions, or
  executive summaries.
---

# ASD-STE100-aligned writing (about 80 percent)

This mode is off for ordinary writing unless the user asks for it.

Official standard: ASD-STE100 Simplified Technical English, Issue 9,
15 January 2025. ASD owns that standard and its dictionary. This skill does
not reproduce the 53 writing rules or the controlled dictionary. Output from
this mode is not certified ASD-STE100 compliance.

Say this once on a draft that uses the mode:

`Writing mode: ASD-STE100-aligned, about 80 percent. Not certified compliance with ASD-STE100 Issue 9.`

## When to use it

Use it after an explicit request, for example:

- "Write this in ASD-STE100."
- "Use Simplified Technical English."
- "Adhere to STE at about 80 percent."

Apply it to the technical body the user named: a procedure, specification
section, work instruction, or technical explanation.

## When not to use it

Do not apply this mode to:

- Ordinary answers, email, or executive summaries
- `INDEX.md`, `DECISIONS.md`, `AGENTS.md`, or `README.md` routing text
- Status values, YAML front matter, or document-control field names
- A later turn, unless the user asks for STE again

## The 80 percent

Apply these controls to procedural and technical sentences:

1. Put one instruction or one fact in each sentence.
2. Use active voice and name the actor.
3. Keep a procedure sentence short. Aim for 20 words. Stop at 25 words and
   split the sentence.
4. Use the same term for the same thing in that document.
5. Do not give one word two meanings in that document.
6. Keep the approved technical name: part name, tool name, document number,
   unit, and site name.
7. Write a warning or a condition before the action it controls.
8. Put steps in the order the reader does them.

Leave about 20 percent unchanged when a strict rewrite would hide meaning:

- Front matter, status lines, and the words "Draft" and "not Released"
- Citations, file paths, and identifiers
- A controlled source term, when a simpler word would change that term
- One sentence that must keep a condition and its result together

## Do not claim

- Do not say the text complies with ASD-STE100.
- Do not say a checker passed the text.
- Do not replace an approved technical term with a guessed simpler word.

Official request page: [https://www.asd-ste100.org/](https://www.asd-ste100.org/)
