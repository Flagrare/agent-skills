# Research: text diffusion, and refining a rough whole

- **Slug:** `2026-12-21-text-diffusion-and-refining-a-whole`
- **Date:** 2026-12-21
- **Status:** complete
- **Triggered by:** While redesigning the fractal-docs skill, the analogy came up that a doc could be written the way a diffusion model makes an image: a rough whole first, then passes that sharpen all of it. This asks how real text diffusion models work and what carries over to a left-to-right model.
- **Informed:** [`/flagrare:fractal-docs`](../../plugins/flagrare/skills/fractal-docs/SKILL.md) (draft, redesign pending)

## Short answer

- Text diffusion models exist (Gemini Diffusion, DiffusionGemma, Mercury, LLaDA). Their measured gain is speed. No human-judged comparison on long-form writing was found, and Google places DiffusionGemma's quality below its left-to-right model.
- Text diffusion has no reliable coarse-to-fine order. Papers disagree on which words settle first, so the image analogy does not hold at the level of tokens.
- Re-opening weak parts across passes helps, and most of the gain comes in the first few passes (Mask-Predict: 18.05 BLEU at 1 pass, 25.94 at 4, 27.03 at 10).
- The coarse-to-fine evidence for text comes from staged, plan-first methods run by left-to-right models (ProGen, Re3, DOC, LongEval), not from diffusion.
- A model revising its own text without outside feedback is unreliable.
- No test was found of "rough whole draft, then refine the whole" on long documents with a prompted model.

The notes follow as written by the researcher, with URLs and a mark for whether each page was read.

---

## Notes: Text diffusion: what it does, what it learned, what transfers to a level-by-level writing loop

Research date: 2026-12-21. Method: web search plus page fetches. Fetches went through a summarizing tool, so "verified" means the fetched page said it, not that I read raw PDFs. PDF fetches failed (binary), so results tables were read from ar5iv or arXiv HTML where marked.

Marks used:
- VERIFIED-RESULTS: I read a page containing the numbers I cite.
- VERIFIED-ABSTRACT: I read the arXiv abstract page only. No numbers beyond the abstract.
- UNVERIFIED: seen only in a search snippet or in another paper's citation.

Labels: "Source shows" is what the page says. "Inference" is mine.

---

### 1. Gemini Diffusion (Google DeepMind)

### What Google states
- Google DeepMind page, https://deepmind.google/models/gemini-diffusion/ (VERIFIED-RESULTS). Described as "our state-of-the-art, experimental text diffusion model". Diffusion models "learn to generate outputs by refining noise step by step", which Google says lets them iterate quickly and correct errors during generation. Google also says it "generates entire blocks of tokens at once" and that this gives more coherent responses than autoregressive models. That coherence claim has no evidence on the page.
- Google blog, https://blog.google/technology/google-deepmind/gemini-diffusion/ (VERIFIED-RESULTS). Announced 2025-05-20 as an experimental research demo behind a waitlist. Says it is faster than Google's fastest model "while matching its coding performance". Says it works like Google's image and video generation. The post does not mention Instant Edit and states no limitations.
- Speed stated by Google: 1,479 tokens per second excluding overhead, 0.84 s overhead, averaged across the reported evals.
- Benchmarks stated by Google, pass@1, vs Gemini 2.0 Flash-Lite (table on the DeepMind page):
  - LiveCodeBench v6: 30.9 vs 28.5. BigCodeBench: 45.4 vs 45.8. LBPP v2: 56.8 vs 56.0. HumanEval: 89.6 vs 90.2. MBPP: 76.0 vs 75.8.
  - SWE-Bench Verified (non-agentic, single-turn edit, 32K prompt cap): 22.9 vs 28.5.
  - GPQA Diamond: 40.4 vs 56.5. AIME 2025: 23.3 vs 20.0. BIG-Bench Extra Hard: 15.0 vs 21.0. Global MMLU Lite: 69.1 vs 79.0.
- Status on the DeepMind page: "currently available as an experimental demo to help develop and refine future models". No pricing, no API, no release date stated.
- The page mentions editing only as a strength of diffusion ("including in editing, for example in math and code"). It describes no separate editing mode.

### What journalists and outside observers report
- VentureBeat, https://venturebeat.com/technology/beyond-gpt-architecture-why-googles-diffusion-approach-could-reshape-llm-deployment (VERIFIED-RESULTS). Hands-on demo: Google's suggested prompts finished in under 3 seconds at about 600 to 1,300 tokens per second. A video-chat app took under 2 seconds against about 7 seconds for Gemini 2.5 Flash. The article names "Instant Edit" as a real-time editing mode but does not say the author tested it. A DeepMind researcher (Brendan O'Donoghue) is quoted on latency and serving cost. No hands-on weaknesses reported. The author's own guess is that fine-grained accuracy and token-level control may be trade-offs. That guess is inference, not a finding.
- Simon Willison, https://simonwillison.net/b/9493 (VERIFIED-RESULTS). Measured 857 tokens per second on the May 2025 preview. Says Google made no further announcements about Gemini Diffusion afterwards.
- Inference from the table (mine, and the DeepMind page fetch said the same): the model leads on code and AIME and trails on science, reasoning, multilingual and the one edit benchmark. Google reports no long-form writing evaluation at all.

### Status as of 2026-12-21
- Gemini Diffusion itself: no evidence found of a public release or API. Source: search summary plus Willison. UNVERIFIED beyond that. Not found in any source I opened: a 2026 update to Gemini Diffusion by name.
- Successor: DiffusionGemma, announced 2026-06-10, https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/ (VERIFIED-RESULTS, Google's own post).
  - Experimental open model, Apache 2.0, 26B total parameters mixture of experts with 3.8B active, built on Gemma 4 plus Gemini Diffusion research.
  - Drafts a block of 256 tokens in parallel per forward pass. Starts from a canvas of random placeholder tokens, makes several refinement passes that "lock in" correct tokens and use them as context, converges. Bidirectional attention inside the block. Google gives no step count.
  - Up to 4x faster on dedicated GPUs. Over 1,000 tokens per second on one H100, over 700 on an RTX 5090. Gains shrink on unified-memory machines and at high batch sizes.
  - Google states output quality is lower than standard Gemma 4 and recommends Gemma 4 when quality matters most. Named uses: in-line editing, code infilling, rapid iteration, non-linear text structure, closing markdown cleanly.
- Outside analysis of DiffusionGemma's decoding order: arXiv 2606.14620, Asaria, Salomone, Gandhi, 2026 (VERIFIED-ABSTRACT). See area 3.

---

### 2. The family

Each entry: mechanism, problem solved, mark.

- **D3PM**, Austin, Johnson, Ho, Tarlow, van den Berg, 2021, arXiv 2107.03006, https://arxiv.org/abs/2107.03006 (VERIFIED-ABSTRACT). Defines diffusion on discrete tokens with a choice of transition matrix: uniform noise, nearest neighbor in embedding space, or an absorbing state (a mask). The absorbing variant is explicitly linked to autoregressive and mask-based models. It fixed the question of how to add "noise" to discrete data. Abstract reports character-level text results and LM1B scaling, no numbers.
- **Diffusion-LM**, Li, Thickstun, Gulrajani, Liang, Hashimoto, 2022, arXiv 2205.14217, https://arxiv.org/abs/2205.14217 (VERIFIED-ABSTRACT). Continuous diffusion on word embeddings: a sequence of Gaussian vectors is denoised step by step into words. The intermediate latents let a gradient-based method steer toward fine-grained controls. Solved controllable generation (six control tasks claimed, no numbers in the abstract). Not the line that scaled.
- **Plaid**, Gulrajani and Hashimoto, 2023, "Likelihood-Based Diffusion Language Models", arXiv 2305.18619, https://arxiv.org/abs/2305.18619 (VERIFIED-ABSTRACT). Continuous diffusion trained for likelihood, with scaling-law study. Plaid 1B reportedly beats GPT-2 124M in likelihood. Solved the "diffusion LMs have no real likelihood" gap. Compute-optimal regime differs from autoregressive.
- **SEDD**, Lou, Meng, Ermon, ICML 2024, arXiv 2310.16834, https://arxiv.org/abs/2310.16834 (VERIFIED-ABSTRACT). Score entropy: learns ratios of the data distribution between token states. Claims 25 to 75 percent lower perplexity than earlier diffusion LMs, 6 to 8 times better generative perplexity than un-annealed GPT-2, similar quality with 32 times fewer network evaluations, and infilling beyond left-to-right prompting. Author claims.
- **MDLM**, Sahoo et al., NeurIPS 2024, arXiv 2406.07524, https://arxiv.org/abs/2406.07524 (VERIFIED-ABSTRACT). Masked (absorbing-state) diffusion with a simplified objective that is a mixture of masked language modeling losses. Encoder-only, supports semi-autoregressive generation of arbitrary length. Closed much of the perplexity gap to autoregressive models. This is the base most later work builds on.
- **LLaDA**, Nie et al., 2025, "Large Language Diffusion Models", arXiv 2502.09992, https://arxiv.org/html/2502.09992v3 (VERIFIED-RESULTS for the items cited). Masked diffusion trained from scratch at 8B, pretraining plus SFT. Sampling remasks the lowest-confidence predicted tokens each step. Competitive with LLaMA3 8B on in-context learning (authors' claim). Reversal poem task, 496 Chinese pairs: forward / reversal accuracy GPT-4o 82.7 / 34.3, Qwen2.5-7B-Instruct 75.9 / 38.0, LLaDA-8B-Instruct 51.8 / 45.6. So LLaDA is worse forward but has the smallest gap. Stated limits: generation length is user-set, no KV cache, sampling algorithms "preliminary", no RL alignment. For LLaDA Instruct, block-style sampling beats pure diffusion on GSM8K (78.6 vs 69.4) and Math (42.2 vs 31.9), which the authors attribute to EOS padding from SFT causing early termination under low-confidence remasking.
- **Block diffusion**, Arriola et al., ICLR 2025 (oral), arXiv 2503.09573, https://arxiv.org/abs/2503.09573 (VERIFIED-ABSTRACT). Autoregressive over blocks, diffusion inside each block. Gives variable length and KV caching, which pure diffusion lacks. This is the "semi-autoregressive" family; DiffusionGemma's 256-token block is the same idea (inference from Google's description).
- **Mercury**, Inception Labs and authors incl. Ermon, Grover, Kuleshov, 2025, arXiv 2506.17298, https://arxiv.org/abs/2506.17298 (VERIFIED-ABSTRACT). Commercial diffusion LLMs, Transformer, predicts multiple tokens in parallel. Mercury Coder Mini 1,109 and Small 737 tokens per second on H100 (per Artificial Analysis, as stated in the abstract). Up to 10 times faster than speed-optimized frontier models at comparable quality (authors' claim). Copilot Arena: second on quality, first on speed. Code focused.
- **Edit Flows**, Havasi, Karrer, Gat, Chen, 2025, arXiv 2506.09018, https://arxiv.org/abs/2506.09018 (VERIFIED-ABSTRACT). Discrete flow with insertion, deletion and substitution as a continuous-time Markov chain. Solves fixed-length, position-locked generation. Claims to beat mask-based construction "by a wide margin" on text and code.
- **Discrete flow matching**, Campbell et al., ICML 2024, arXiv 2402.04997, https://arxiv.org/abs/2402.04997 (VERIFIED-ABSTRACT). Extends flow matching to discrete states with continuous-time Markov chains. Discrete diffusion is a special case. Evaluated on proteins, not text.
- **ReMDM**, Wang, Schiff, Sahoo, Kuleshov, NeurIPS 2025, arXiv 2503.00307 v4, https://arxiv.org/html/2503.00307v4 (VERIFIED-RESULTS). Remasking sampler for pretrained masked models. See area 3.
- **RemeDi**, Huang, Wang, Chen, Qi, 2025, arXiv 2509.23653, https://arxiv.org/abs/2509.23653 (VERIFIED-ABSTRACT). The model predicts a per-token confidence and remasks low-quality tokens; trained with SFT then RL. Claims best open-source diffusion LM results, no numbers on the page.
- **Diffusion Forcing**, Chen et al., 2024, arXiv 2407.01392, https://arxiv.org/abs/2407.01392 (VERIFIED-ABSTRACT). Each token in a sequence carries its own independent noise level, so a causal next-token model can predict future tokens without fully denoising the past. Evaluated on video and planning, not text.
- **Diffusion in Diffusion**, Ma, Cui, Han, Wang, 2026, arXiv 2601.13599, https://arxiv.org/abs/2601.13599 (VERIFIED-ABSTRACT). Draft-then-refine for block diffusion: small-block draft, then a global bidirectional pass with confidence-based remasking. OpenWebText generative perplexity 25.7 to 21.9 with 26 percent of the baseline fine-tuning budget. Marked work in progress. Generative perplexity is a weak quality measure (ReMDM authors say it can be gamed).
- **Anchored Diffusion LM**, Rout, Caramanis, Shakkottai, 2025, arXiv 2505.18456, https://arxiv.org/abs/2505.18456 (VERIFIED-ABSTRACT). Argues diffusion LMs lag because important tokens are masked early in the forward process. Two stages: predict important "anchor" tokens, then fill the rest conditioned on them. Up to 25.4 percent perplexity gain and higher MAUVE than autoregressive baselines (authors' claim). This is the nearest diffusion analogue of ProGen.
- **Segment-Level Diffusion**, Zhu et al., ACL 2025, arXiv 2412.11333, https://arxiv.org/abs/2412.11333 (VERIFIED-ABSTRACT). Diffusion over latent segment representations, decoded by an autoregressive decoder. Aimed at long-form. Claims competitive or better fluency, coherence and contextual compatibility on four datasets, no numbers on the page.
- **Stop-Think-AutoRegress (STAR-LDM)**, Lovelace et al., arXiv 2602.20528, https://arxiv.org/abs/2602.20528 (VERIFIED-ABSTRACT). An autoregressive model pauses to refine a semantic plan with latent diffusion, then continues. Reports above 70 percent LLM-judge win rate on narrative coherence and commonsense. Judge and baselines not described on the page.
- **FReDA**, Sun et al., 2026, arXiv 2606.08357, https://arxiv.org/abs/2606.08357 (VERIFIED-ABSTRACT). No hand-designed corruption process: the model's own drafts are the intermediate states and a learned refiner moves the draft toward the target. Self-refinement or best-of-N. 4B model up to 15 points absolute gain on reasoning and code, 1.5 to 1.8 times speedup (abstract).
- **FS-DFM** (Apple and Ohio State, long passages in 8 refinement rounds). Seen only in a press snippet via search (9to5mac). UNVERIFIED. Do not cite numbers.

---

### 3. What gets decided first, and can it be revised

### Image analogy: is there a coarse-to-fine order in text?
Mixed. The evidence does not show a clean "layout first" in text.

- Source shows, entities first. Wang, Devasier, Li, 2026, "What Gets Unmasked First?", arXiv 2605.31564, https://arxiv.org/abs/2605.31564 (VERIFIED-ABSTRACT). On graph-to-text with LLaDA and Dream, masked diffusion unmasks entities first, then relational and function words, and structural tokens last, with no order supervision. SFT harmed this: sentence-ending structural tokens got anchored early, which fixes output length, and led to omitted or hallucinated information. A training-free down-weighting of structural-token confidence recovered +9.4 BLEU-4. Narrow setting (graph-to-text).
- Source shows, the opposite claim. SemMask, Chen, Cheng, Jiang, Gu, 2026, arXiv 2611.19560, https://arxiv.org/abs/2611.19560 (VERIFIED-ABSTRACT). States that diffusion LMs "often decode function words first", which hurts writing and code. Fix: keep semantic tokens unmasked during training so they decode earlier. Abstract gives only "comparable to strong autoregressive baselines", no numbers. A search summary said it uses HANNA and CommonGen with GPT-5.1 scoring (UNVERIFIED; the abstract page did not mention them).
- Inference: these two disagree, so word-type order depends on model, training and task. Do not assume content words settle first.
- Source shows, confidence-first looks left to right. Yao, 2026, arXiv 2606.00997, https://arxiv.org/abs/2606.00997 (VERIFIED-ABSTRACT, LLaDA-2.1): confidence-first reveal order on content tokens closely resembles left-to-right. Changing reveal order alone shifts target log-likelihood by up to 0.49 nats per token.
- Source shows, DiffusionGemma. Asaria, Salomone, Gandhi, 2026, arXiv 2606.14620, https://arxiv.org/abs/2606.14620 (VERIFIED-ABSTRACT, 686 prompts, six regimes): "neither parallel nor block-autoregressive", weak left-to-right bias that strengthens at coarser measurement, large simultaneous commit batches, structured JSON committed in essentially arbitrary order, commit confidence tracks correctness on math but carries no signal on factual recall, commits end in a short late burst. Accuracy matches Gemma 4. A search snippet gave Kendall tau of about 0.43 to 0.60 (UNVERIFIED; not on the abstract page).
- Source shows, decoding biases. Huang et al., ACL 2026, arXiv 2508.13021, https://arxiv.org/abs/2508.13021 (VERIFIED-ABSTRACT): uncertainty-based decoding has a "rigid boundary bias" and "trivial token bias"; their calibration (Uncode) gains over 7 percent on reasoning and planning benchmarks.
- Source shows, dependency order. Yu et al., 2026, "Ready, Fire, Aim", arXiv 2601.22035, https://arxiv.org/abs/2601.22035 (VERIFIED-ABSTRACT; an earlier search result titled it "Thinking Out of Order"). When the answer is placed before its reasoning, LLaDA and Dream with uncertainty-based decoding usually emit the answer first. With reversed lines they still produce prerequisites first for 65 to 79 percent of dependencies (random 50, left-to-right 0). Bad sampling settings push the model back to left-to-right, and in-context examples move it toward dependency order. A frozen autoregressive model got dependency-aligned generation from a masked-diffusion adapter of about 1 percent of its parameters.
- Source shows, theory. Cai and Li, 2026, arXiv 2603.22248, https://arxiv.org/abs/2603.22248 (VERIFIED-ABSTRACT): an entropy-sum rule gives ε-accurate sampling in Õ(H(X0)/ε) iterations; more iterations are needed when the target has more entropy.
- Oldest evidence, Mask-Predict (area 6): early passes make low-context guesses and later passes re-mask the lowest-probability ones. Best analogue of "coarse first".

### Can a committed token be revised?
- Plain masked diffusion cannot. Source shows (ReMDM paper, VERIFIED-RESULTS): once unmasked a token is fixed, even if wrong, because the decoded positions are sampled independently in parallel. Their example: "She sell" when "They sell" or "She sells" was needed.
- ReMDM, https://arxiv.org/html/2503.00307v4. OpenWebText with nucleus sampling, MAUVE (higher is better): autoregressive 0.760 at T=1024. MDLM 0.042 / 0.037 / 0.035 at T=1024 / 2048 / 4096. ReMDM 0.403 / 0.610 / 0.656. At T=128 / 256 / 512, ReMDM 0.057 / 0.216 / 0.350 vs MDLM 0.015 / 0.023 / 0.031. Quality keeps rising with steps for ReMDM, so remasking turns extra steps into quality. LLaDA-8B-Instruct: Countdown 45.2 to 46.1, TruthfulQA ROUGE-1 delta 27.1 to 29.5. Small gains on downstream tasks. Even at 4096 steps ReMDM stays below the autoregressive baseline on MAUVE.
- RemeDi (area 2): trained confidence head decides what to remask.
- Counter-evidence. Frković et al., 2026, "Re-evaluating Confidence Remasking", arXiv 2606.12232, https://arxiv.org/abs/2606.12232 (VERIFIED-ABSTRACT): WINO, Saber and COVER match confidence-based unmasking alone (Fast-dLLM) at common short block lengths; gains appear only at longer block lengths; they conclude the model, not the remasking rule, is the bottleneck. Remasking is not a free fix.
- Raw confidence misleads: Kim et al. 2025, cited in a 2026 paper, found raw confidence can unmask wrong tokens while step-to-step stability tracks correctness. UNVERIFIED (seen cited, not opened).

### What goes wrong when it cannot revise
- Incoherent local combinations from parallel independent sampling (ReMDM example above).
- Early structural commitment: SFT anchored sentence-ending tokens early and fixed length (2605.31564).
- Premature EOS and degenerate order at long block length: LLaDA authors blame EOS padding for the pure-diffusion deficit on GSM8K and Math (VERIFIED-RESULTS). A search snippet says LLaDA 1.5 set EOS confidence to zero and raised HumanEval from 47.6 to 49.4 (UNVERIFIED, from a snippet).
- Boundary and trivial-token biases (2508.13021).

---

### 4. Guidance and conditioning

- Prompt conditioning: in masked diffusion the prompt tokens are simply unmasked positions that every step attends to (inference from the mechanism in MDLM, LLaDA and SEDD). Nothing is "written first", so the prompt steers every step.
- Classifier-free guidance for text: Li et al., 2025, "Adaptive Classifier-Free Guidance via Dynamic Low-Confidence Masking", arXiv 2505.20199, https://arxiv.org/abs/2505.20199 (VERIFIED-ABSTRACT). Standard CFG uses a fixed unconditional input; A-CFG re-masks the tokens the model is least sure of each step to build a moving unconditional input. 3.9 points gain on GPQA over standard CFG.
- Gradient control: Diffusion-LM controls via gradients on continuous latents, six control tasks (VERIFIED-ABSTRACT; no numbers).
- Infilling: SEDD claims infilling beyond left-to-right prompting that matches nucleus sampling quality (VERIFIED-ABSTRACT). LLaDA's reversal poem result shows bidirectional conditioning (area 2). Google names code infilling and in-line editing as DiffusionGemma uses and says earlier tokens depending on later ones is where bidirectional attention helps (VERIFIED-RESULTS, Google's blog); Google gives no number for that. Search results also listed adaptive-length infilling work (arXiv 2609.02108) and prompt infilling (2604.03677), UNVERIFIED, not opened.
- Length is the weak constraint: LLaDA length is a user-set hyperparameter; Mask-Predict needs length candidates (area 6).
- What this makes easy (inference, from the above): fill the middle given both ends, write an answer that must agree with a later part, satisfy constraints that touch the whole text, and write the ending before the middle. What is not shown by any source I read: a measured advantage on long-form prose of any of these.
- Sudoku: Google says Unsloth fine-tuned DiffusionGemma to solve Sudoku, a task it says autoregressive models struggle with (Google blog, VERIFIED-RESULTS, no numbers).

---

### 5. Known weaknesses

- Steps versus quality: more steps help when the sampler can revise (ReMDM above). For plain MDLM, MAUVE barely moves from 1024 to 4096 steps (0.042 to 0.035). Mask-Predict BLEU rises sharply to about 4 iterations then flattens (area 6). LLaDA states steps trade efficiency against quality.
- Evaluation is inconsistent: Bertolani et al., 2026, "Diffusion Language Models: An Experimental Analysis", arXiv 2606.19475, https://arxiv.org/abs/2606.19475 (VERIFIED-ABSTRACT) benchmarked 8 diffusion LMs on 8 tasks, says setups differ so models are hard to compare, and that generation-time choices (steps, block size, parallel unmasking) strongly shape the quality-efficiency trade-off.
- Reasoning and agents: Google's own table shows GPQA 40.4 vs 56.5, BIG-Bench Extra Hard 15.0 vs 21.0. Lu et al., ACL 2026, "The Bitter Lesson of Diffusion Language Models for Agentic Workflows", arXiv 2601.12979, https://arxiv.org/abs/2601.12979 (VERIFIED-ABSTRACT): diffusion LMs repeat attempts, fail to branch under feedback, and struggle with strict formats like JSON under noise; they work in non-causal roles such as summarizing memory and choosing tools.
- Repetition: Mask-Predict's first pass had 16.72 percent repeated tokens, falling to 1.07 percent by pass 4 (VERIFIED-RESULTS). Parallel prediction creates repetition and refinement removes it.
- Variable length: block diffusion's motivation is fixed-length output; LLaDA length is user-set; Mask-Predict needs length candidates. Mercury, Gemini Diffusion and DiffusionGemma publish no length handling in the pages I read.
- Cost: speed wins are at low batch size (Google, DiffusionGemma blog). Google says at high-volume cloud serving the advantage shrinks and serving cost may rise. Quality is below standard Gemma 4.
- Long outputs: nobody I found reports a controlled long-document comparison. Closest items: Segment-Level Diffusion (qualitative claims, abstract only); Diffusion in Diffusion (perplexity); DiffusionGemma's block is 256 tokens (Google), so long documents are chained blocks (inference: that makes it semi-autoregressive at document scale).
- Direct comparison on long-form writing quality: NOT FOUND. A search summary pointed to SemMask using HANNA and CommonGen against Qwen2.5-7B-Instruct but I could not confirm numbers or a winner. The honest finding is a gap in the literature.

---

### 6. Older relatives

All claims below on order of content and measured gain.

- **Mask-Predict**, Ghazvininejad, Levy, Liu, Zettlemoyer, EMNLP 2019, arXiv 1904.09324, via https://ar5iv.labs.arxiv.org/html/1904.09324 (VERIFIED-RESULTS). Order: pass 1 predicts all target words in parallel; each later pass re-masks the n lowest-probability words (n shrinks linearly: 90 percent masked at pass 1, 80 percent at pass 2 for T=10) and re-predicts them with the rest as context. WMT14 En-De BLEU, base model with 10 length candidates: T=1 18.05, T=4 25.94, T=10 27.03. Autoregressive transformer base 27.74 (beam 5), large 28.60. So about 0.7 BLEU below the base autoregressive model at 10 passes. Abstract: over 4 BLEU above prior non-autoregressive systems, within about 1 BLEU of a left-to-right transformer. Repeated tokens: 16.72 percent at T=1, 5.40 at T=2, 2.03 at T=3, 1.07 at T=4, 0.72 at T=5. Length candidates: 1 gives 26.56, 2 gives 27.03, 3 gives 27.09, 9 gives 26.42, gold length 27.27. Speed: T=4 with 2 candidates is over 3 times faster than the baseline at about 2 BLEU cost. Note: the paper text and its table disagree on one speedup claim; I did not use it.
- **Levenshtein Transformer**, Gu, Wang, Zhao, NeurIPS 2019, arXiv 1905.11006, https://arxiv.org/abs/1905.11006 (VERIFIED-ABSTRACT). Order: repeated rounds of deletion and insertion on the whole sequence, length changes dynamically. Same model used for translation, summarization and post-editing of an existing draft. Abstract claims comparable quality with much better efficiency, no numbers.
- **Insertion Transformer**, Stern, Chan, Kiros, Uszkoreit, 2019, arXiv 1902.03249, https://arxiv.org/abs/1902.03249 (VERIFIED-ABSTRACT). Order: tokens inserted anywhere; trainable for left-to-right, binary-tree order, or all valid orders. Needs only logarithmically many decoding iterations (inference: balanced tree order, which is the coarse-to-fine split of a sentence by midpoint). Abstract says it recovers the Transformer's performance on WMT14 En-De with that logarithmic count; no BLEU in the abstract.
- **ProGen**, Tan, Yang, Al-Shedivat, Xing, Hu, NAACL 2021, arXiv 2006.15720, via https://ar5iv.labs.arxiv.org/html/2006.15720 (VERIFIED-RESULTS). Order: stage 1 writes the most informative words (TF-IDF ranked) as a keyword sequence, later stages insert more words, final stage is the full passage. Each stage is a fine-tuned BART; each stage's vocabulary contains the previous one's, so later stages can correct earlier ones. Stage coverage: 2-stage first stage about 25 percent of content; 4-stage 15, 20, 25 percent for the first three. Data: CNN News (average 512 tokens) and WritingPrompts (average 437), 1,000 training documents each. Human eval on CNN (50 examples per model, 3 raters, moderate agreement 0.52): passage coherence 1 to 5: BART 2.95, GPT2-Small 3.41, Summary-planning baseline 3.37, ProGen-4 3.83. Coherent sentences: 70.29, 74.69, 76.19, 86.22 percent. Fluency about the same (4.39 to 4.59). More stages helped: FBD-D 39.94 (2 stages), 38.30 (3), 36.49 (4). Training noise removed hurts (FBD-D 36.49 to 39.78 for 4-stage). With gold first-stage keywords the 2-stage model reached FBD-D 30.16 vs 39.94, so plan quality caps the output. Limits: small human eval, 2 to 4 stages tested. Weakest point for the design: ProGen was trained as a pipeline of fine-tuned models, not prompted.
- **Coarse-to-fine and hierarchical generation with prompting-era models:** Re3 (Yang, Tian, Peng, Klein, EMNLP 2022, arXiv 2210.06774, https://arxiv.org/abs/2210.06774, VERIFIED-ABSTRACT): plan, generate with plan and state in the prompt, rerank, edit; human raters scored plot coherence +14 points and premise relevance +20 points over direct generation by the same model, stories over 2,000 words. DOC (Yang, Klein, Peng, Tian, ACL 2023, arXiv 2212.10077, https://arxiv.org/abs/2212.10077, VERIFIED-ABSTRACT): detailed hierarchical outline plus a controller; +22.5 points plot coherence, +28.2 outline relevance, +20.7 interestingness over Re3.

---

### 7. Making an ordinary autoregressive LLM refine a whole draft

- Self-Refine, Madaan et al., 2023, arXiv 2303.17651, https://arxiv.org/abs/2303.17651 (VERIFIED-ABSTRACT, preprint, no peer venue listed). One model drafts, critiques, revises, repeatedly. Reports about 20 points absolute average gain over one-step generation across 7 tasks (GPT-3.5, ChatGPT, GPT-4). The abstract gives no per-task breakdown and no failures. Later critiques below.
- Negative result, Huang et al., ICLR 2024, "Large Language Models Cannot Self-Correct Reasoning Yet", arXiv 2310.01798, https://arxiv.org/abs/2310.01798 (VERIFIED-ABSTRACT): without external feedback, models struggle to self-correct and sometimes get worse. Their scope is reasoning, not prose.
- Negative and balanced, Kamoi et al., TACL 2024, arXiv 2406.01297, https://arxiv.org/abs/2406.01297 (VERIFIED-ABSTRACT): prompted models have not shown successful self-correction from their own feedback except on tasks suited to it; it works with reliable external feedback or large-scale fine-tuning; many studies use weak baselines or unequal compute. A search summary adds that decomposable responses are an exception (UNVERIFIED beyond the search summary; the abstract page supports "particularly well suited to it").
- Plan first beats write directly on long text, though this is plan-then-write, not refine-the-whole:
  - LongEval, Wu et al., 2025, arXiv 2502.19103, https://arxiv.org/html/2502.19103v1 (VERIFIED-RESULTS, arXiv subset only, own benchmark): overall score direct to plan-based Qwen2.5-72B 60 to 86, GPT-4o 61 to 82, Llama3.3-70B 63 to 81. Length-following direct 21 (GPT-4o), 58, 55; plan-based 93, 98, 97. Authors' conclusion: plan-based is more suitable for long text.
  - Re3 and DOC (area 6).
  - IS-CoT, arXiv 2606.09709, ACL 2026 (https://arxiv.org/abs/2606.09709): the search summary reports sharp drop in quality and "length collapse" past about 2,000 words and gains from interleaved Plan-Write-Reflect. I could not read the page (PDF failed), so UNVERIFIED. Treat as a pointer, not evidence.
  - A 2026 comparison of outline stages (arXiv 2608.26177, Song) exists; PDF unreadable; UNVERIFIED.
- Diffusion-flavoured drafts for autoregressive models: STAR-LDM (area 2) bolts a latent diffusion plan onto an autoregressive model: more than 70 percent judge win rate on narrative coherence (abstract only).
- Direct test of "whole rough draft then refine whole beats one left-to-right pass" with a prompted model on long documents: NOT FOUND. No source I read ran it and no one reported a negative result specific to it. The nearest evidence is Self-Refine (positive, average, abstract only) against Huang and Kamoi (negative or conditional without external feedback). Search for "diffusion-style prompting" returned only trained diffusion models.
- Also not found: any published study comparing coarse-to-fine multi-pass rewriting against single-pass writing at equal token cost on long documents. Kamoi's point about equal compute applies to any such claim.

---

### What transfers to a level-by-level writing loop run by a left-to-right model

Throughout: mine, labelled as inference where no source shows it.

### Carries over
1. **Fix a small, high-information skeleton first, then fill.** ProGen (human coherence 2.95 to 3.83, measured), Re3 and DOC (plan/outline gains), LongEval (plan-based beats direct on length and score), and Anchored Diffusion (diffusion models do better when anchor tokens are fixed first) agree. Diffusion in text has no stable "layout first" on its own: confidence-first order looks left to right (2606.00997) and two analyses disagree on whether function words or entities come first. So the loop should impose the coarse level, not hope it emerges. Plan quality caps output (ProGen gold plan gap: FBD-D 30.16 vs 39.94).
2. **Make each level nest inside the previous one, with the previous level visible and revisable.** ProGen nested vocabularies "so later stages can correct earlier mistakes". Insertion Transformer's tree order shows a logarithmic number of passes if each pass inserts in every gap.
3. **Allow revision of committed text, and aim revision at the weakest parts, not at everything.** Plain masked diffusion fails here (ReMDM: MAUVE 0.042 for MDLM vs 0.656 for ReMDM at 4096 steps). Mask-Predict re-masks the lowest-confidence 90, 80, 70... percent of tokens and fixes repetition within 3 to 4 passes. In the loop, the equivalent is a per-level pass that rewrites flagged spans while keeping the rest as context. Caveat: Frković et al. found remasking helped only at long block lengths, and Huang and Kamoi found self-assessed correction often fails without outside signal. So the loop needs a check that does not rely on the model's own opinion (a rubric, a retrieval fact check, a length or coverage count, a judge from a different model).
4. **Steer every pass with the same target.** Diffusion conditioning and CFG use the prompt at every step; A-CFG helps by re-masking uncertain tokens. In the loop, every pass should receive the same brief plus the current whole draft, and diffs between passes should stay small after the early ones.
5. **Few passes at coarse levels, more where the draft is weak.** Mask-Predict reaches near its best at about 4 passes (BLEU 25.94 at T=4 vs 27.03 at T=10), ProGen improved with 2, 3, 4 stages, ReMDM kept improving with more steps because it could revise. Inference: a handful of levels (about 3 to 4) and a stop when changes shrink, rather than a fixed large number.
6. **Re-state global constraints each pass** (length, ending, coverage). Diffusion models handle length badly (user-set, candidate lists) and structural tokens committed early fix length (2605.31564). A text loop controlled by an LLM can count and correct length each pass.
7. **Infilling and editing are real strengths in the diffusion papers.** Bidirectional conditioning (LLaDA reversal result, SEDD infilling claim, Google's stated uses). A prompted model can imitate this by giving it the text before and after a gap and asking for only the gap, though that comparison was not measured by any source I read.

### Does not carry over
1. **Parallel simultaneous token prediction.** The speed and the "She sell" incoherence both come from independent parallel sampling. A left-to-right model writing a pass sequentially has neither the speed gain nor that failure; it has its own failure instead (earlier choices stay in context and bias the rewrite). Speed numbers (1,479 tokens per second, 4x) are irrelevant to the design.
2. **A noise schedule or token-level confidence.** The mask rate and the "lowest probability tokens" rule need token probabilities. In a prompted loop, confidence must come from an explicit check or from log-probs if the API gives them. Without it, the model's own judgment of what is weak is the exact thing Huang and Kamoi found unreliable.
3. **Claimed coherence advantage of diffusion.** Google says whole blocks give more coherent text; no source shows it, DiffusionGemma's quality is below standard Gemma 4, and no long-document comparison exists. Do not design on the assumption that diffusion writes better prose.
4. **Order emerging on its own.** In diffusion LMs the order that appears is a decoding artifact (boundary bias, trivial token bias, EOS anchoring), not a learned writing plan. The coarse-to-fine order must be an explicit part of the loop.
5. **Training-based fixes.** RemeDi, ProGen's noising, SemMask and Uncode involve training or fine-tuning. Only their idea transfers: show later stages imperfect earlier output (ProGen's noise ablation: 36.49 to 39.78 FBD-D without it) so the writer is not thrown by flawed input.

### Risks to plan for (inference)
- Self-revision can degrade text when the only feedback is the model's own (Huang, Kamoi). Use external checks and keep a way to reject a pass that scores worse.
- Compare against a fair baseline of one pass given the same total tokens (Kamoi's point).
- Block length matters: remasking effects appeared at longer block lengths only. Test on a document-length draft, not a short one.
- Plan-then-write results (LongEval, Re3, DOC) are the strongest measured evidence and are not the same as refine-the-whole-draft. The design's distinct claim (rough whole, then sharpen the whole) has no direct measured support in what I found.

---

### Not found
- Any controlled, human-judged comparison of diffusion vs autoregressive long-form document writing.
- Gemini Diffusion: any benchmark on writing, any published step count, any public detail on Instant Edit beyond VentureBeat naming it, any 2026 status for it by name.
- Any study of prompting a standard LLM into a whole-draft coarse-to-fine refine loop versus single-pass writing on long documents.
- Raw per-token-type commit-order numbers (period, EOS, content words) in free-form prose.
- Full text of IS-CoT (2606.09709), the 2026 outline-stage comparison (2608.26177), Kim et al. 2025 on KL stability, FS-DFM; these are pointers only.
