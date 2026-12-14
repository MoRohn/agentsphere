<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/05-runtime-dark.png">
  <img src="../../assets/sections/05-runtime-light.png" alt="Runtime" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Case study · Local inference

<p><strong>You are here:</strong> Case study · Local inference · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="offensive-security-agent.md">Offensive security agent</a></p>


Two posts about running models cheaper and closer: Microsoft's bitnet.cpp, and Samsung's LittleBit. Both point at real projects. Both compress the conditions behind the figures.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/sources.svg" width="17" alt=""> Sources | [@oliviscusAI](https://x.com/oliviscusAI/status/2108786434991923251), [@thesupermannx](https://x.com/thesupermannx/status/2108098865073410484) |
| <img src="../../assets/native/posted.svg" width="17" alt=""> Posted | 2026-10-10 and 2026-10-08 |
| <img src="../../assets/native/concept.svg" width="17" alt=""> Concept | [Efficient inference](../05-runtime-infra/efficient-inference.md) |

## The situation

Agents multiply forward passes, so inference efficiency is an agent topic. The posts arrived as "you can run a huge model on a CPU" and "you can shrink 13B parameters under a gigabyte." The projects behind the names are public. The posts compress the caveats.

## Side by side

| Compare · bitnet.cpp · LittleBit |
| :--- |
| <strong>Primary source</strong><br>**bitnet.cpp** — [microsoft/BitNet](https://github.com/microsoft/BitNet), [paper](https://arxiv.org/abs/2410.16144)<br>**LittleBit** — [paper](https://arxiv.org/abs/2506.13771), [code](https://github.com/SamsungLabs/LittleBit), [Samsung write-up](https://research.samsung.com/blog/LittleBit-Ultra-Low-Bit-Quantization-via-Latent-Factorization) |
| <strong>What is documented</strong><br>**bitnet.cpp** — The project also reports a 100B CPU run and an x86 energy reduction range ending at 82.2%<br>**LittleBit** — The storage result concerns Llama 2 13B. The kernel speedup concerns a 70B layer. |
| <strong>What cannot be inferred</strong><br>**bitnet.cpp** — The same efficiency on your hardware or the same quality after changing models<br>**LittleBit** — A kernel speedup for an entire agent or an XOR-only model |
| <strong>Project link in the post?</strong><br>**bitnet.cpp** — Shortened. The repo above is the official project<br>**LittleBit** — The links above are the public project |

## What to use

Cite the paper's range and its qualifiers. Measure cost per successful agent task if you adopt either stack. See [evals](../06-evals/index.md).

## What to leave

The XOR story. A 100B CPU claim used as a planning number. Any speedup you have not tied to a hardware line and a baseline.

## Sources

- [@oliviscusAI](https://x.com/oliviscusAI/status/2108786434991923251)
- [@thesupermannx](https://x.com/thesupermannx/status/2108098865073410484)
- Primary links in the table.

## Continue

- Next study: [Offensive security agent](offensive-security-agent.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)
