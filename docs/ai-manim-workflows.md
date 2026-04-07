# AI + Manim Workflow Research (2024-2026)

## Prompt Engineering for Manim

### What Works
- **Two-stage generation (plan then code)** outperforms single-shot. Manimator: structured Markdown scene description first, then code generation.
- **Role-playing + few-shot examples** in system prompt. "Detailed, stage-wise and role-playing instructions combined with few-shot examples yielded the most consistent results."
- **Explicit constraints:** "No external dependencies," "Always add title and outro," specify target audience.
- **Version-aware prompting:** Must specify "Manim CE v0.20.x" -- ManiBench documents 145 incompatibilities between ManimGL and Manim CE.
- **RAG on Manim docstrings** reduces hallucinated function calls.
- **Few-shot examples** are the only strategy measured to improve executability (+11.1%).

### Common Failure Modes
- **Syntactic hallucinations:** LLMs invent non-existent classes (e.g., `MCircle`) or use deprecated signatures. Most common failure.
- **ManimGL vs Manim CE confusion:** Models mix APIs from both variants.
- **Visual-logic drift:** Code runs but animation doesn't convey the intended concept.
- **Low pedagogical richness:** Average coverage across 9 models was only 0.17. Animations are functional but educationally shallow.

### Model Performance (ManiBench)
| Model | Executability (Pass@1) | Version Conflict Rate |
|---|---|---|
| Claude Sonnet 4 | 66.7% | 0% |
| Kimi K2.5 | 66.7% | 8.3% |
| Gemini 2.5 Pro | 33.3% | 0% |

## Existing Pipelines

### Generative Manim (`marcelo-earth/generative-manim`)
Most mature open platform. GPT-4o, Claude Sonnet 3.5, fine-tuned models. 3-stage fine-tuning: SFT on 5,000+ pairs, DPO using render success/failure, GRPO with renderer as reward. Web demo at generative-manim.vercel.app.

### Code2Video (`showlab/Code2Video`)
Academic Planner-Coder-Critic pipeline. Vision-language model as Critic reviews rendered frames. 40% gain on teaching metrics over direct generation. "Agentically generated videos outperform professional human-made tutorials."

### Manimator (July 2025 paper)
Two-stage: scene description + code gen. DeepSeek V3 for code, Gemini 2.0 Flash for PDF parsing. Scored 0.845 overall on TheoremExplainBench.

### Topic2Manim (`mateolafalce/topic2manim`)
Four-stage: Script → Audio (TTS) → Manim code (with audio duration for sync) → Video compilation. ~60s videos.

### MathMatrixMovies
Gemini Pro 1.5 + Azure TTS via manim-voiceover + Llama 3 for metadata. Cost: $0.21/video. 8 retry attempts max. Post-render review sends 30 keyframes to Gemini.

### manim-mcp (`paulnegz/manim-mcp`)
MCP server for Claude/Cursor. 4-agent pipeline, RAG over 5,300+ docs (3,140 3B1B scenes, 1,652 API sigs). Self-learning error correction.

## Multi-Agent Approaches

### Math-To-Manim (`HarleyCoops/Math-To-Manim`)
6-agent swarm: ConceptAnalyzer → PrerequisiteExplorer → MathematicalEnricher → VisualDesigner → NarrativeComposer → CodeGenerator. Three implementations: Google ADK (Gemini), Anthropic SDK (Claude), Kimi K2.5 Swarm.

### Code2Video
Planner-Coder-Critic tri-agent. Critic = vision-language model reviewing rendered frames.

### manim-generator (`makefinks/manim-generator`)
Code Writer + Code Reviewer feedback loop. LiteLLM for model routing. Vision-enabled review of rendered frames. Public benchmark at manim-bench.makefinks.dev.

### Bleu AI
Orchestrator + parallel executor agents. Sub-5-min latency for 1-min videos. Claude Sonnet 4 + manim-voiceover + ElevenLabs.

## Key Lessons

### The Most Important Insight
**AI can handle "storyboard → code" but fails at "concept → storyboard."** (Vivek Karmarkar post-mortem)

AI produces "performance theater: animations that look like educational content but don't actually teach." Specific failures:
- Vector addition: AI skipped the insight that addition IS component decomposition
- Circle area: labeled dimensions without explaining WHY unwrapping produces those dimensions
- Derivative of sine: couldn't construct the geometric proof

**Pen-and-paper test:** If you can't explain it on a blackboard, AI won't find it either.

**The human provides the "aha moment." AI handles the animation.**

### Practical Tips
- Cap retries at 5-8 -- beyond that LLMs circle
- Multi-model review catches what single-model loops miss
- Fine-tuning on small datasets (63 examples) shows surprising gains
- Manim's renderer as reward signal makes RL training unusually tractable
- Cost is low: ~$0.21/video
- MCP server approach gaining traction (10+ repos, 2025-2026)

## Key Repos
| Project | URL |
|---|---|
| Generative Manim | github.com/marcelo-earth/generative-manim |
| Code2Video | github.com/showlab/Code2Video |
| Math-To-Manim | github.com/HarleyCoops/Math-To-Manim |
| manim-generator | github.com/makefinks/manim-generator |
| manim-mcp | github.com/paulnegz/manim-mcp |
| Topic2Manim | github.com/mateolafalce/topic2manim |
| manim-skill | github.com/Yusuke710/manim-skill |
| manim-voiceover | github.com/ManimCommunity/manim-voiceover |
