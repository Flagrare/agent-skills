# Research: decision models (Jev and local alternatives) for the career entry pipeline

- **Slug:** `2026-12-03-decision-models-for-career-entries`
- **Date:** 2026-12-03
- **Status:** complete
- **Triggered by:** the career mirror assigned entry types by a rule, so no entry was ever a reflection; the user suggested a Jev-like model for the decisions around each entry.
- **Informed:** the career entry pipeline in `plugins/flagrare/lib/career/backup.py`: it keeps the Claude writer judging the type, with no decision model added.

## Question

Can a decision model, one that returns a typed answer with a probability instead of text, make the yes/no and pick-one calls around a career entry (its type, whether it is safe to publish, whether it names or blames someone) better than a rule or a general LLM, and can it run locally or on an account the user already has?

## Sources

### [local-jev README](https://github.com/amithgc/local-jev)
- **Authors / Org:** amithgc (not affiliated with TypeSafe)
- **Type:** open-source project
- **Published:** unknown
- **Accessed:** 2026-12-03
- **Relevance:** high
- **What this contributed:** the wire format (`POST /v1/systemone`, a `state` plus named questions of type `noul`, `choice` up to 255 options, or `score` up to 10 levels, each answer with probabilities and a confidence), a fully local server on Apple Silicon, and measured numbers: default `llm-qwen3.5-4b` (9.32 GB, about 8.5 GB memory) scores 80.5% on JevBench public against 86.6% published for hosted Jev, median 651 ms on an M4 Max. It also says nothing leaves the machine after the first model download.
- **Quoted:**
  > "No model in local-jev ever generates text"

### [Ollama introduces support for Jev-style decision models](https://alternativeto.net/news/2026/9/ollama-introduces-support-for-jev-style-decision-models-for-local-ai-processing/)
- **Authors / Org:** AlternativeTo (news, uncredited author)
- **Type:** news article
- **Published:** 2026-10-01
- **Accessed:** 2026-12-03
- **Relevance:** medium
- **What this contributed:** Ollama 0.35+ exposes the same `/v1/systemone` endpoint with `nimble`, `tev1` and `tev1:0.8b`, so an Ollama install already on the machine can serve decisions. The 91 ms per decision figure is Ollama's own claim on an M5 Max.

### [Jev decision models: what you need to know and why](https://www.thoughtworks.com/en-ec/insights/blog/generative-ai/jev-decision-models-what-need-know-why)
- **Authors / Org:** Thoughtworks (interview with Ben O'Mahony)
- **Type:** engineering blog
- **Published:** 2026-10-12
- **Accessed:** 2026-12-03
- **Relevance:** medium
- **What this contributed:** framing: Jev is from TypeSafe, launched mid-September 2026, returns only structured probabilistic decisions, and fits evaluation and confidence gates around an agent rather than writing.

### [Top open-source Jev alternatives](https://www.datacamp.com/blog/top-open-source-jev-alternatives)
- **Authors / Org:** DataCamp
- **Type:** engineering blog
- **Published:** 2026-09-23
- **Accessed:** 2026-12-03
- **Relevance:** medium
- **What this contributed:** the hosted model's weights and architecture are not public; open options are Laya (ModernBERT-based, 322M to 421M), Bespoke Nimble (Qwen3.5-9B with LoRA) and Kev (0.8B to 9B). Its advice, shared by local-jev: act on high confidence, escalate low confidence to a human or a larger model.

### [tev1 on the Ollama library](https://ollama.com/library/tev1:latest)
- **Authors / Org:** Together AI (model), Ollama (library page)
- **Type:** vendor doc
- **Published:** unknown
- **Accessed:** 2026-12-03
- **Relevance:** high
- **What this contributed:** `tev1` is a fine-tune of Qwen3.5 (4B and 0.8B), so it inherits whatever approval an employer gives Qwen models. Decision models are served through the API only, not the Ollama CLI or its SDKs.

### [Laya on GitHub](https://github.com/NandhaKishorM/laya) and [its Hugging Face card](https://huggingface.co/convaiinnovations/laya)
- **Authors / Org:** Embedding Space (convaiinnovations on Hugging Face)
- **Type:** open-source project
- **Published:** ongoing
- **Accessed:** 2026-12-03
- **Relevance:** high
- **What this contributed:** Laya has two engines. The `Router` runs ModernBERT-large (421M, Apache-2.0, 512 to 1024 tokens) with no LLM, but its base checkpoints are near chance zero-shot (0.362 on typed decisions against a 0.461 majority baseline), so it needs fitting on the user's own labels. The newer default `laya.Agent()` puts a decision engine on a frozen Qwen3.5-0.8B reader. Both serve the Jev wire format (`laya-serve`, `POST /v1/systemone`).
- **Quoted:**
  > "a fast base to specialise, not a zero-shot decision engine"

## Synthesis

A decision model does not write, so it cannot replace the Sonnet writer. It fits the decisions around each entry: the entry type (`choice` over build, impact, goal, reflection), and publish-safety checks (`noul`: names a person, blames someone, leaks an amount, unexplained insider term) that today are a regex ([local-jev](#local-jev-readme)). Its value over the regex and over asking the writer is the probability: a confident answer is applied, a low one goes to the user ([DataCamp](#top-open-source-jev-alternatives)).

It can run locally, with nothing leaving the machine: local-jev on Apple Silicon, or Ollama's decision models through the same endpoint ([Ollama](#ollama-introduces-support-for-jev-style-decision-models)). Local accuracy trails hosted Jev (80.5% against 86.6% on JevBench), so the confidence gate matters. Hosted Jev sends company work facts to a new vendor, which needs the employer's approval first, and costs money per call. The local models are fine-tunes of open-weight models (`tev1` is Qwen3.5), so the employer's list of approved open models decides whether they can be used.

For an employer that bans Qwen and its derivatives, Laya is the only candidate, and only with a non-Qwen reader. Its decision engine (`vegaml`, vega-U) ships a Qwen3.5-0.8B reader by default and a ready Gemma 3 1B reader as an option. Attaching any other reader runs the default Qwen reader first to make training targets, unless `attach(..., repo_or_path=<the Gemma 3 reader dir>)` makes Gemma 3 the anchor instead. That way no Qwen weights are downloaded or run. Laya's ModernBERT `Router` is near chance before fitting ([Laya](#laya-on-github-and-its-hugging-face-card)), so it was not tested.

### Benchmark on our own entries (2026-12-03)

20 held-out career entries, 5 of each type, with the type the Sonnet writer had judged as the label. Laya was calibrated on the other 202 entries; Gemma 4 E2B was attached with Gemma 3 1B as the anchor, on 424 entry texts (holdout cosines 0.66 and 0.83, against the 0.8 Laya calls good). The Claude models read the same 20 entries in one prompt, with no examples.

| Classifier | Type matches | Notes naming a person, flagged | Per entry |
|---|---|---|---|
| Claude Haiku | 20/20 | 5/5 | 0.9 s |
| Claude Sonnet | 19/20 | 4/5 | 0.6 s |
| Laya + Gemma 3 1B | 9/20 | 3/5 | 0.3 s |
| Laya + Gemma 4 E2B | 5/20 | 3/5 | 0.9 s |

Laya abstained on 78 of its 80 type answers across the four runs, called most goals and builds "impact", and flagged blame and amounts in entries both Claude models scored at or below 0.25 for either. Calibration changed its probabilities but not one pick. The labels come from Sonnet, which favors the Claude models, but not by a margin this size. The pipeline keeps the Claude writer judging the type, and Haiku is the cheaper fallback if a separate classifier is ever needed.

## Downstream uses

- Chat answer to the user on 2026-12-03 about running a decision model next to the entry writer.
- The benchmark above, which kept the type decision with the Claude writer in `plugins/flagrare/lib/career/backup.py`.
