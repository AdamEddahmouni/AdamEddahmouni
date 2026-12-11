<div align="center">

<picture>
  <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/studio-v4/presentation/hero/hero-mobile-dark.webp">
  <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/hero/hero-mobile-light.webp">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/studio-v4/presentation/hero/hero-desktop-dark.webp">
  <source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/hero/hero-desktop-light.webp">
  <img width="100%" src="./assets/studio-v4/presentation/hero/hero-desktop-dark.webp" alt="Adam Eddahmouni — Engineering Studio. Dramatic teal and copper mathematical terrain with large editorial name typography.">
</picture>

</div>

I'm Adam, a Mechanical Engineering student at Penn State (class of 2029). I build open-source research software, developer tooling, and market-data systems that show their evidence instead of asserting it. I'm open to internships and research collaborations.

<p align="center">
  <a href="https://www.linkedin.com/in/adameddahmouni/"><picture><source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/buttons/linkedin-light.webp"><img src="./assets/studio-v4/presentation/buttons/linkedin-dark.webp" width="145" alt="Connect on LinkedIn"></picture></a>
  <a href="#selected-work"><picture><source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/buttons/projects-light.webp"><img src="./assets/studio-v4/presentation/buttons/projects-dark.webp" width="145" alt="Explore selected projects"></picture></a>
  <a href="https://adameddahmouni.github.io/nosograph/"><picture><source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/buttons/research-light.webp"><img src="./assets/studio-v4/presentation/buttons/research-dark.webp" width="145" alt="Read NosoGraph research documentation"></picture></a>
  <a href="mailto:adameddahmouni@gmail.com"><picture><source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/buttons/contact-light.webp"><img src="./assets/studio-v4/presentation/buttons/contact-dark.webp" width="145" alt="Contact Adam by email"></picture></a>
</p>

## What I build

- **Research software:** biomedical evidence graphs that keep every claim tied to its source, direction, and uncertainty.
- **Developer tooling:** deterministic contracts that tell AI coding agents what they may run, touch, and must verify.
- **Market-data systems:** read-only screeners and paper-only workstations whose decisions can be replayed and checked.

## Selected work

### NosoGraph

<p align="center">
  <a href="https://github.com/AdamEddahmouni/nosograph">
    <picture>
      <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/studio-v4/presentation/gallery/nosograph-mobile-dark.webp">
      <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/nosograph-mobile-light.webp">
      <source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/nosograph-desktop-light.webp">
      <img width="480" src="./assets/studio-v4/presentation/gallery/nosograph-desktop-dark.webp" alt="NosoGraph project card: disease records feeding typed claims and four distinct evidence states. Conceptual artwork, not a product screenshot.">
    </picture>
  </a>
</p>

Connects disease records from MONDO, HPO, PubMed, ClinicalTrials.gov, Open Targets, and GWAS sources to typed claims, and keeps each claim's evidence direction (supports, contradicts, or inconclusive) and source. Missing data stays `unknown` instead of being filled in. The public alpha documents 25 pipeline adapters and a 3,334-test offline suite.

`Python` · `Research software` · `v0.3.0 public alpha`  
[Explore repository](https://github.com/AdamEddahmouni/nosograph) · [Documentation](https://adameddahmouni.github.io/nosograph/) · [Research DOI](https://doi.org/10.5281/zenodo.22055279)

### Agent-Ready

<p align="center">
  <a href="https://github.com/AdamEddahmouni/agent-ready">
    <picture>
      <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/studio-v4/presentation/gallery/agent-ready-mobile-dark.webp">
      <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/agent-ready-mobile-light.webp">
      <source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/agent-ready-desktop-light.webp">
      <img width="480" src="./assets/studio-v4/presentation/gallery/agent-ready-desktop-dark.webp" alt="Agent-Ready project card: one contract branching into verified instruction adapters for five coding agents. Conceptual artwork, not a product screenshot.">
    </picture>
  </a>
</p>

A `package.json` for AI coding agents. One schema-validated `agent-ready.yaml` declares allowed commands and protected paths, then generates AGENTS.md, CLAUDE.md, `.cursorrules`, and Copilot and Gemini instructions from it. The project documents 15 CLI commands and 1,162 automated tests.

`TypeScript` · `Developer tooling` · `5 agent adapters`  
[Explore repository](https://github.com/AdamEddahmouni/agent-ready)

### Short Squeeze Screener

<p align="center">
  <a href="https://github.com/AdamEddahmouni/short-squeeze-screener-internship">
    <picture>
      <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/studio-v4/presentation/gallery/short-squeeze-screener-mobile-dark.webp">
      <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/short-squeeze-screener-mobile-light.webp">
      <source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/short-squeeze-screener-desktop-light.webp">
      <img width="480" src="./assets/studio-v4/presentation/gallery/short-squeeze-screener-desktop-dark.webp" alt="Short Squeeze Screener project card: a bar series across a threshold line, highlighting one candidate reading. Conceptual artwork, not a product screenshot.">
    </picture>
  </a>
</p>

Ranks possible short-squeeze candidates from structured market data, with data-quality checks on every run. It runs locally and read-only, and a frozen demo mode makes runs repeatable. It does not place orders or claim predictive accuracy.

`Python 3.12` · `Quantitative research` · `FROZEN_DEMO`  
[Explore repository](https://github.com/AdamEddahmouni/short-squeeze-screener-internship) · [Getting started](https://github.com/AdamEddahmouni/short-squeeze-screener-internship/blob/main/short-squeeze-core/docs/getting-started.md)

### Integrated Market Platform

<p align="center">
  <a href="https://github.com/AdamEddahmouni/Integrated-Market-Platform">
    <picture>
      <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/studio-v4/presentation/gallery/integrated-market-platform-mobile-dark.webp">
      <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/integrated-market-platform-mobile-light.webp">
      <source media="(prefers-color-scheme: light)" srcset="./assets/studio-v4/presentation/gallery/integrated-market-platform-desktop-light.webp">
      <img width="480" src="./assets/studio-v4/presentation/gallery/integrated-market-platform-desktop-dark.webp" alt="Integrated Market Platform project card: price candles and a checked evidence path over market terrain. Conceptual artwork, not a product screenshot.">
    </picture>
  </a>
</p>

A local research workstation that connects screening, order-flow analysis, and short-squeeze research to evidence-checked decisions and simulated execution. Every paper decision records its inputs, checks, and fill assumptions so it can be replayed.

`Python` · `TypeScript` · `Simulated execution only`  
[Explore repository](https://github.com/AdamEddahmouni/Integrated-Market-Platform) · [Website](https://adameddahmouni.github.io/Integrated-Market-Platform/)

## Engineering evidence

NosoGraph's research pipeline preserves the chain from source records to validated claims, evidence direction, and source snapshots. Supporting, contradictory, inconclusive, and unasserted evidence remain distinct rather than collapsing into a single verdict.

<picture>
  <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/evidence/pipeline-mobile-dark.svg">
  <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/evidence/pipeline-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/evidence/pipeline-desktop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/evidence/pipeline-desktop-light.svg">
  <img width="100%" src="./assets/evidence/pipeline-desktop-dark.svg" alt="NosoGraph evidence pipeline: sources, adapters, normalization, claims, evidence states, provenance and accessible outputs.">
</picture>

<details>
<summary><strong>Real capture: the public Evidence Explorer</strong></summary>

<br>

<p align="center">
  <img width="100%" src="./assets/evidence/authentic/evidence-explorer.webp" alt="The NosoGraph Evidence Explorer: a dark research interface with disease context, typed claims, evidence direction, and provenance for each claim.">
</p>

<sub>Interface capture published in the public NosoGraph repository. Research software, not clinical guidance, and not a hosted demo.</sub>

</details>

The work is inspectable in the repositories: [NosoGraph's evidence model](https://github.com/AdamEddahmouni/nosograph/blob/master/docs/architecture/evidence-model.md), [Agent-Ready's CLI reference](https://github.com/AdamEddahmouni/agent-ready/blob/main/docs/specification/cli-reference.md) and [recorded adapter outputs](https://github.com/AdamEddahmouni/agent-ready/tree/main/compatibility/adapter-output/v2), and the [screener's CLI documentation](https://github.com/AdamEddahmouni/short-squeeze-screener-internship/blob/main/short-squeeze-core/docs/CLI.md).

## Skills and stack

**Languages and frameworks:** Python · TypeScript · JavaScript · React · Next.js · Node.js · FastAPI  
**Data and infrastructure:** MongoDB · Supabase · Redis · Docker · GitHub Actions · Git  
**Practices:** schema validation · provenance tracking · deterministic tooling · offline test suites

## GitHub activity

<picture>
  <source media="(max-width: 767px) and (prefers-color-scheme: dark)" srcset="./assets/activity/activity-mobile-dark.svg">
  <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="./assets/activity/activity-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity/activity-desktop-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/activity/activity-desktop-light.svg">
  <img width="100%" src="./assets/activity/activity-desktop-dark.svg" alt="Dated public commit activity across the four featured repositories, represented by a generated teal calendar.">
</picture>

## Contact

I'm happy to talk about internships, research collaborations, engineering software, agent tooling, or market-data systems.

**[Email](mailto:adameddahmouni@gmail.com)** · **[LinkedIn](https://www.linkedin.com/in/adameddahmouni/)** · **[GitHub](https://github.com/AdamEddahmouni)** · **[Research documentation](https://adameddahmouni.github.io/nosograph/)**

<sub>Project artwork is conceptual illustration, not screenshots or real market or medical data; the Evidence Explorer capture is a real interface. NosoGraph is research software, not medical advice. The screener and Integrated Market Platform give no investment advice and place no real trades.</sub>
