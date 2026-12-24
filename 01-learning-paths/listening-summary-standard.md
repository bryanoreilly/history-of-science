# Learning-path listening summary standard

Applies to every new or substantively revised learning-path entry, including book chapters, audiobook chapters, videos, lectures and guided readings. Legacy entries are a backfill queue, not automatically compliant. This standard does not require narrative summaries for people, elements, concepts, technologies or other canonical records.

## Required section

Use the exact level-two heading **Listening summary** after source and coverage information and before reference tables. Nest optional spoken headings at level three. Write complete, original, coherent paragraphs that work without a screen. A short source note and detailed evidence, timelines, exercises, maps and cross-references remain separate. The Atlas defaults to this section for read-aloud; extended and selected-section reading can include other eligible prose without duplication.

## Editorial requirements

1. Open with a memorable central question, observation, or historical situation; explain why the chapter or episode matters.
2. Follow a logical narrative through the source's principal themes. Explain what happens, how and why; define unfamiliar terms when they first occur. Use concrete analogies or thought experiments, then explain their limits. When history matters, explain what was known before, what changed and what followed.
3. Explain relationships across fields and concepts in natural language, not just a list of names. Use meaningful canonical text links where appropriate; prerequisites progress from intuitive to optional advanced material. Distinguish documented historical influence from educational connections.
4. Write for listening: short-to-medium paragraphs, natural transitions, explain symbols and numbers in words, no dependence on diagrams or tables, no pasted transcripts, URLs, dense citations or unexplained jargon in the narrated section. Source notes immediately following it link to supporting references and timestamps/page locators. Avoid unnecessary plot-by-plot retelling of copyrighted material; prioritize transformative explanation and study guidance.
5. Aim for roughly three to eight minutes of spoken explanation (about 450–1,200 words for typical substantial chapters/videos); adjust to genuine source scope and learner needs rather than pad. A concise overview alone is insufficient when reliable material supports a fuller explanation. Finish with a memorable synthesis.
6. Verify claims with actual consulted evidence. Clearly label a partial source or metadata-only stub when access is limited; do not expand an unverified chapter into a fabricated detailed narrative. Keep evidence gaps explicit and add the listening summary when adequate coverage becomes available.
7. Review by reading it aloud or evaluating it as spoken prose. Confirm that a listener could follow the explanation with the screen off; check source accuracy, completeness, relevant cross-disciplinary connections, heading boundaries, and absence of private progress or copied text. Add concise references, exercises, and graph links separately.

The reference pilot is [Veritasium: rainbows](veritasium/rainbows-and-light.md). Existing entries may have a brief Summary or no comparable narrative; upgrade them selectively when revisiting or through an explicitly authorized backfill. Atlas should label legacy fallback summaries honestly, not imply that all entries meet this standard.

## Links and visual aids

Follow the [learning-path links and visual enrichment standard](../_schemas/learning-path-visual-links.md): link each unambiguous known biography mention with normal relative Markdown, request a vetted first-mention portrait for Atlas, and separate visual captions from spoken text.


## Extended reading and section selection

Keep the required Listening summary as the conversational default. Write supplemental historical, scientific and engineering explanations as ordinary level-two sections after it, with level-three headings as needed. Extended reading combines the summary and eligible supplemental prose; selected-section reading allows learners to choose an individual heading, including optional review exercises. Use complete prose and meaningful canonical link labels. Do not duplicate the listening summary simply to enable extended reading.

The Atlas skips tables, fenced code, diagrams, reference/navigation sections, maps and citation-only material by default. Keep references in their own sections or as separate trailing links; avoid raw URLs or dense citations in the narrative. A scientific diagram can have a separate natural-language explanation rather than an automatically narrated caption. Review and exercises are selectable separately, not included in extended reading by default.

Optional author instructions are standalone Markdown comments immediately following a heading (blank lines allowed):

```markdown
## Additional explanation
<!-- narration: extended -->

Original explanatory prose.

## Review exercises
<!-- narration: review -->

Optional questions.

## References
<!-- narration: skip -->
```

An instruction applies to that heading and its descendants, until the next heading of equal or higher level. Skip takes precedence over descendant instructions. Use extended only for eligible explanatory prose, and never to force tables or source lists into playback. No new canonical YAML fields are required. Markdown comments are hidden in the Atlas rendered view.

The Atlas's [narration implementation standard](https://science-atlas-knowledge.linenhatch13.chatgpt.site/docs/narration-standard.md) documents voice selection, playback pacing, Follow text, individual reading scopes and SSML export. Device voice preferences and progress are browser-local and are not part of the canonical repository.
