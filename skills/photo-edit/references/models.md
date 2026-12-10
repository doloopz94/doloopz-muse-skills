# Models found 2026-10-31

Searched Hugging Face and GitHub for the best instruction-based
photo editing models. Ranks and licences below are as found on
2026-10-31 and should be rechecked before a new recommendation,
because this field moves fast.

## Qwen-Image-Edit-2511 — recommended for photos of people

- Maker: Alibaba Qwen team. Licence: Apache 2.0, free and usable
  commercially.
- What it claims: better consistency than Qwen-Image-Edit-2509,
  mitigates image drift, improves character consistency, integrates
  LoRA capabilities, and strengthens geometric reasoning.
- Why it fits pengguna: it is presented as solving facial distortion
  and loss of identity in AI photo editing, preserving identity
  while changing clothing, background, or lighting, including
  multi-person group photos.
- Try it free: Qwen Chat image editing, or the Hugging Face Space
  for Qwen-Image-Edit-2511. A 4-bit quantized copy exists for
  consumer GPUs with 16 to 24 GB VRAM.
- Prompt shape from the community skill for this model family:
  one sentence, one change, then a keep list for local edits, and
  one edit per pass. Chains of two or three short edits beat one
  compound prompt. It re-synthesizes, so byte-exact untouched
  areas need a mask or crop and stitch.

## Bria Fibo 2.0 — top open-weights editing score, non-commercial only

- Maker: Bria AI. Model: 8B parameters, one model for generation
  and editing, with masked edit and multi-reference modes.
- Rank claimed 20 October 2026: number 1 in image editing and
  number 2 in text-to-image among open-weights models on
  Artificial Analysis, 1087 Elo for editing against 1083 for
  Qwen-Image-2.1, with overlapping intervals, so the top two are
  statistically tied.
- Licence: CC BY-NC 4.0, non-commercial only. Commercial use
  needs a separate agreement with Bria.
- Limit: the Hugging Face repository is gated, and the structured
  caption helper depends on a Gemini API key, so setup is heavier.

## FLUX.1 Kontext Dev and FLUX.2 Klein — most stable across chained edits

- Maker: Black Forest Labs. Kontext Dev: 12B parameters, strong
  instruction adherence and character consistency across
  successive edits. The FP8 scaled version fits in about 20 GB.
- Licence: FLUX.1 Kontext Dev is under the FLUX.1
  Non-Commercial Licence. Do not recommend it for commercial work.
- Newer: FLUX.2 Klein 9B and 4B, October 2026, for editing from
  an instruction and reference images, up to 4K. The 4B Klein
  model is Apache 2.0. Treat it as promising and newer, and
  recheck its editing quality before relying on it for people.

## OmniGen2 — lightweight alternative

- A smaller open-source editor noted for instruction adherence
  and a reflection mechanism for iterative self-correction, and
  for running in about 17 GB VRAM. Consider it when Qwen is not
  available, not as the first choice for face-critical photos.

## GitHub workflows worth knowing

- ComfyUI is the usual local host for these models, with native
  workflows for Qwen-Image-Edit, FLUX Kontext, and MOSS-Image-Edit.
- The JahJedi image-promter skill on Hugging Face collects the
  prompt rules for the Qwen and Flux family and was a source for
  the prompt shape in SKILL.md.
- A ComfyUI node pack for Krea 2 identity-preserving editing
  exists for that model family, but Krea 2 was not the
  recommendation here because Qwen covers the same need with a
  clearer licence.

## Sources checked 2026-10-31

- Hugging Face model page for briaai/Fibo-2.0-dev and the
  Artificial Analysis editing board summary.
- Hugging Face and news coverage of Qwen-Image-Edit-2511,
  including its character consistency claims and Apache 2.0
  licence.
- Search summaries for FLUX.1 Kontext Dev, FLUX.2 Klein, and
  OmniGen2, including VRAM and licence notes.
- The JahJedi image-promter skill notes on the Qwen edit prompt
  shape and the re-synthesis limit.
