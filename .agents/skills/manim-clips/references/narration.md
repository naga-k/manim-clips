# Narration Guide

Use this when writing or revising `self.voiceover("...")` text.

## Default Tone

For internal technical videos:

- Sound like a competent coworker explaining the system.
- Be calm, direct, and concrete.
- Assume the audience includes both developers and stakeholders.
- Avoid sales tone, dramatic reveals, and generic AI-explainer phrasing.

## Core Rule

Write narration as spoken explanation first.
Then derive on-screen labels, lists, and highlights from that narration.

Don't write bullet text for the screen and then reuse it as the voiceover.

## Beat Structure

For most beats, use:

1. Claim
2. Concrete example
3. Why it matters
4. Handoff to the next beat

Example pattern:

- Claim: "These items still need to be compared."
- Example: "Some reduce outages, others reduce storm damage, and others reduce overload risk."
- Why it matters: "Those measures are useful, but they are not directly comparable."
- Handoff: "That is why the system needs a common scoring approach."

## What Usually Sounds Bad

These patterns often produce unnatural TTS:

- Fragment stacks:
  `"Metric A. Metric B. Metric C."`
- Repeated thesis lines:
  `"These are different measures. These are completely different units."`
- Empty transitions:
  `"And here is the problem."`
- Slide narration:
  reading labels instead of explaining their meaning

## Better Patterns

Instead of this:

```python
with self.voiceover(
    "Metric A. Metric B. Metric C. "
    "These are different units."
):
```

Prefer this:

```python
with self.voiceover(
    "One item may be measured by reliability impact. "
    "Another may be measured by avoided damage per dollar. "
    "A third may be measured by risk removed. "
    "Those measures are all useful, but they are not directly comparable."
):
```

Instead of this:

```python
with self.voiceover(
    "Task A. Task B. Task C."
):
```

Prefer this:

```python
with self.voiceover(
    "Some tasks replace aging equipment. "
    "Some harden the system against severe weather. "
    "Others add capacity where the system is under strain."
):
```

## Review Checklist

Before final render, check each beat:

- Does it sound like a person speaking, not a slide being read?
- Is there a clear idea in the beat?
- Does the example support the point?
- Is the interpretation built into the narration, instead of added as a separate summary line?
- Does the beat hand off naturally to the next one?
- Would a human-sounding voice make any stiffness more obvious?

If any answer is "no", rewrite before using premium TTS.

## TTS Normalization

When using ElevenLabs or any other realistic TTS, normalize text into the exact spoken form you want.

Official reference:

- https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices.md

Expand or rewrite text that often gets misread:

- Abbreviations when the full spoken form is clearer
- Units and symbols
- Currency
- Dates and times
- Phone numbers
- URLs
- Keyboard shortcuts

Examples:

- `Dr.` -> `Doctor`
- `100km` -> `one hundred kilometers`
- `100%` -> `one hundred percent`
- `$42.50` -> `forty-two dollars and fifty cents`
- `2024-01-01` -> `January first, two thousand twenty-four`
- `14:30` -> `two thirty PM`
- `555-555-5555` -> `five five five, five five five, five five five five`
- `example.com/docs` -> `example dot com slash docs`
- `Ctrl + Z` -> `control z`

Use context for abbreviations:

- Expand shorthand when that is what should be spoken.
- Keep the short form only if the spoken short form is genuinely correct.
- Be careful with ambiguous abbreviations that change meaning by context.

For names, acronyms, and unusual terms:

- Don't trust the default pronunciation if it matters.
- Prefer alias-based replacements or pronunciation dictionaries where supported.
- Check model support before relying on phoneme tags.

Normalization should improve clarity without making the script sound robotic. After expanding text, read the line aloud again and smooth any awkward wording.
