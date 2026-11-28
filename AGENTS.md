# AGENTS.md — Awesome Agent Testbeds

Read this file before changing the catalog. It applies to human contributors and AI coding agents.

## Project identity

**Repository:** `awesome-agent-testbeds`

**Purpose:** Curate open, runnable environments where AI agents can act on a stateful system and have task outcomes checked.

This is an awesome list, not an agent framework, leaderboard, or general catalog of papers and tools. Its value is accurate, source-backed information that helps developers choose and run a testbed.

## Scope

Include coding and terminal tasks, browser and web application tasks, desktop and operating-system tasks, API and business workflows, data and research tasks, security and robustness exercises, and simulation or game environments.

Do not add mobile or phone-agent environments. Do not list general-purpose agents, frameworks without a connected runnable environment, generic tool or skill lists, static question-answering datasets, closed products without reproducible task material, or unverified or unusable projects. Runners and adapters belong only in a separate subsection when they help execute a listed environment.

## Inclusion requirements

Before adding an entry, verify from a primary source that:

1. The agent can take actions in a stateful environment.
2. The task objective and setup or access instructions are documented.
3. A success check is documented, or the source clearly says evaluation is not built in.
4. The official source and license have been checked.
5. Current maintenance status has been checked where possible.

Prefer open, repeatable, documented environments usable outside their original research team. Do not copy entries in bulk from another list.

## Required entry fields

Use the format in [CONTRIBUTING.md](CONTRIBUTING.md). Record the official link, agent task, interaction method, environment, success check, reset behavior, requirements, license, and last-checked date whenever the source provides them. Write `Not stated` for unavailable details; never guess.

Use short, factual descriptions. Do not add star counts, rankings, unsupported claims, or claims that an environment was tested locally unless it was. Distinguish a benchmark, environment, dataset, and runner. Mark research-only, archived, hosted-only, or costly options clearly. Move inactive projects to an archived section rather than silently deleting their history.

A category should be active only when it has at least two meaningful entries. Avoid duplicates across categories.

## Research and review

Read the official README and documentation before adding an entry. Prefer canonical repositories or project pages. Recheck an entry if someone reports a broken link, license change, or setup change. Keep a last-checked date in YYYY-MM-DD format.

Automation checks formatting, duplicate URLs, required fields, and links. It does not approve entries, determine whether a project belongs, or claim that a benchmark was executed. Every entry needs human review.

## Repository changes

Keep the first version as Markdown and lightweight GitHub Actions. Do not add a website, database, public leaderboard, sign-in, user-data collection, or an LLM judge. Keep documentation in plain English. Follow the pull-request checklist in the template.
