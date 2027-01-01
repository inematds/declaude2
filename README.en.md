# Panic at Anthropic: $200 billion lost in two days, and De-Claude

[![Panic at Anthropic: $200 billion lost in two days, and De-Claude](guia/assets/banner-en.jpg)](https://inematds.github.io/declaude2/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

In December 2026, Anthropic, the company behind Claude, lost more than $200 billion in market value in two trading days. That same week, De-Claude was born: a protest against a new restriction in Claude. No one has proven that one caused the other. Days later, a hidden test was found in the Claude desktop app. This free kit explains the case, looks for any trace of that test on your computer and shows what to do today. It's for anyone who used the app in December. You need Codex or Claude Code to use the ready-made prompt, or Python 3.9 or newer to use the program.

**This is not official.** It is a kit by INEMA, with no connection to Anthropic or Sift. It was tested with sample folders on Linux, and **not** on real Macs or Windows computers. The kit and the guide were made with help from Claude, which is Anthropic's own AI: check the code and the sources.

## 📖 User guide

The case day by day, the Umber Finch × Sift table and the 4 things to do today: **https://inematds.github.io/declaude2/guia/en/**

## Ask your AI to do it with you

Close the Claude app completely, open Codex or Claude Code in the terminal and paste the text from **[pedidos/confira-meu-computador.en.md](pedidos/confira-meu-computador.en.md)**. It only reads the app's own files. Whatever the AI reads goes through the company that runs it. If you don't want that, use the program below or look in the folder yourself, as the [guide](https://inematds.github.io/declaude2/guia/en/#parte-3) shows.

## How much it costs

Nothing. The guide, the program and the prompt are free, and the program uses no AI and no internet. If you paste the prompt into Codex or Claude Code, it uses the limit of the plan you already have. Depending on your account, going over the limit may lead to extra charges, so check the rules on each one's official website. The kit charges nothing.

## What's in the kit

This kit helps you find out whether the December test left a trace on your computer, and what to do with the answer. For that, you get:

| Item | What it's for |
|---|---|
| [`confere.py`](confere.py) | looks for the three Umber Finch files, the logs and the Sift signal, and explains each answer in Portuguese, English or Spanish |
| [`pedidos/`](pedidos/) | the ready-made prompt for your AI to do a similar search, in three languages |
| [`testes/`](testes/) | 14 tests that check the answers on sample folders and that nothing was changed |
| [`guia/`](guia/) | the case explained, with sources |

There is no playbook here. To build a system that switches to another AI when one stops, follow the [Declaude playbook](https://github.com/inematds/declaude/blob/main/PLAYBOOK.en.md).

## How INEMA does it: independence from AL3 to AL5

AL is the [autonomy level](https://www.inema.club/ia/niveis-de-autonomia-da-ia): how much of a task the AI drives. Here, the AI is one part: the rules, the recipes, and the projects live in files that Claude and Codex read.

In **exb** ([EngineBridge](https://github.com/inematds/enginebridge)), an open tool from INEMA, a file says which AI does each step. A watcher checks the usage of each subscription every five minutes. At 90%, it sends a warning, and it did so on December 28, 2026. At 98%, it is programmed to move new jobs to the backup, which is another account or another AI. As of January 1, 2027, no automatic switch had been recorded.

| Level | Who does what | Open parts |
|---|---|---|
| AL3 | You and the AI build together | [Agente por peças (Agent from parts)](https://inematds.github.io/agente-por-pecas-kit/guia/en/), [Fluxo salvo (Saved workflow)](https://inematds.github.io/fluxo-salvo/guia/en/), [exb-kit](https://inematds.github.io/exb-kit/guia/en/) |
| AL4 | The AI does it, and you review before it goes out | [inemaccbot](https://inematds.github.io/inemaccbot/guia/en/), [Portão das 5 perguntas (5-question gate)](https://inematds.github.io/portao-5-perguntas/guia/en/) |
| AL5 | It runs on its own, at the scheduled time, and calls you on exceptions | [Execução longa (Long-running execution)](https://inematds.github.io/execucao-longa/guia/en/), [Espera sem você (Waiting without you)](https://inematds.github.io/espera-sem-voce/guia/en/), [EngineBridge](https://inematds.github.io/enginebridge/guia/en/) |

Tasks involving money, contracts, health, or customer data stop at AL4: a person checks them first.

**What is still missing:** 7 of the 41 steps recorded from November 20 to December 20, 2026 ran on both AIs, the result still changes when the AI changes (if you switch, test again), and exb is not yet connected to all systems.

**Where to find it:** [INEMA.CLUB](https://inema.club), open and free, is the foundation. [INEMA.PRO](https://inema.pro) is the subscription, with the complete library and learning tracks. The map of the structure is in the [exb-pub guide](https://inematds.github.io/exb-pub/guia/en/).

---

## Technical installation

Only the standard library of Python 3.9 or newer. Tested on Linux with Python 3.12, on January 1, 2027.

```bash
git clone https://github.com/inematds/declaude2
cd declaude2
python3 testes/teste_confere.py
python3 confere.py --lang en
```

On Windows, use `py` instead of `python3`.

| Command | What it does |
|---|---|
| `python3 confere.py` | searches the app's folders |
| `python3 confere.py --pasta CAMINHO` | searches the folder you choose (can be repeated) |
| `python3 confere.py --lang en` | answers in English (`es` for Spanish) |
| `python3 confere.py --json` | answers in JSON, for another program to read |

Exit code: `0` = found a trace; `1` = searched and found nothing; `2` = could not check.

**Where it looks**

| System | Data folder |
|---|---|
| Mac | `~/Library/Application Support/Claude` and logs in `~/Library/Logs/Claude` |
| Windows | `%LOCALAPPDATA%\Claude-Data`, `%APPDATA%\Claude` and the folders of the store version |
| Linux | `~/.config/Claude` |

**What each signal means**

| Signal | Answer |
|---|---|
| `umber-finch.json` | the app asked the server for permission; on its own, it does not prove the test ran |
| `umber-finch-2.json` (Mac only) or `[umber-finch] worker forked` in the logs | the test was activated |
| `umber-finch-3.json` | the server accepted a report; there is no way to know from here what was in it |
| `s-cdn.anthropic.com` (or one of Sift's own domains) in the cache | there is an address linked to Sift there; on its own, this does not confirm that anything was sent and does not show titles |

**Limits.** Finding a file does not prove that your data was sent, and not finding one does not prove that nothing happened: the app deletes logs over time. The program does not check your browser, your phone, Claude Code in the terminal or the check called Glistening Summit, from the website's code. Do not publish the app's files: they may contain keys and data from your account.

## The process, start to finish

| Step | What | Command | Who |
|---|---|---|---|
| 1 | Close Claude completely | in the app itself | 🧠 you |
| 2 | Look for the trace | `python3 confere.py --lang en`, or paste the prompt into your AI | ⚙️ program or 🤖 AI |
| 3 | Save the result | `python3 confere.py --lang en > minha-conferencia.txt` | 🧠 you |
| 4 | Update Claude on your computer (20.3155.2 or newer on the stable channel, the default) and on your phone, open it again and review your privacy settings | in the app itself | 🧠 you |
| 5 | Move your instructions into a file and try them in another AI | [Declaude kit](https://inematds.github.io/declaude/guia/en/) | 🧠 you + 🤖 AI |

For anyone changing the kit: if you changed `confere.py` → `python3 testes/teste_confere.py`; if you changed the prompt → change it in all three languages and in the guide.

## Who discovered it, and the sources

The kit builds on the work of these people:

- [LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report): opened the hidden module and published the technical report.
- [WildVariable](https://x.com/WildVariable01/status/2137028909870858703): brought the discovery to the public.
- [LayoutXML (Rokas)](https://github.com/LayoutXML/Umber-Finch-check): showed what each file means. Their program also looks for Glistening Summit.
- [Patrick Wardle, Objective-See](https://objective-see.org/blog/blog_0x8B.html): analyzed the Mac version.
- [David Bellamy](https://github.com/DavidBellamy/claude-sift-beacon-evidence): showed a conversation title being sent to Sift.

Official Anthropic pages: [the fraud prevention test](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude), [the titles sent to Sift](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) and [the December 18 block](https://www.anthropic.com/news/expanding-safeguards-ai-research).

MIT License.
