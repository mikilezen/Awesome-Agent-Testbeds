# Contributing

Thanks for helping keep this catalog practical and accurate. Please read [AGENTS.md](AGENTS.md) before proposing an entry.

## What belongs

Propose an environment, benchmark, simulator, or task suite where an agent takes actions in a stateful system and the outcome can be checked. It must have a primary source, an explained task, setup or access instructions, and a documented success check (or a clear statement that evaluation is not built in).

Mobile and phone-agent environments are out of scope. Do not submit standalone agent frameworks, generic tool lists, static question-answering sets, or closed products without reproducible tasks.

## Verify before proposing

Read the official project README and documentation. Check the license and the latest meaningful maintenance activity. Do not infer missing details or claim that you ran an environment unless you did. Mark archived, research-only, hosted-only, paid, or hardware-intensive options clearly.

Use `Not stated` when a source does not provide a required detail. Use the date you checked the primary source in YYYY-MM-DD format.

## Entry format

Add entries under the appropriate category heading using this format:

```markdown
### Project Name

- **What it is:** One-sentence description of the environment.
- **Agent task:** What the agent does.
- **Interface:** Browser, shell, GUI, API, code, or other.
- **Environment:** Local, Docker, VM, hosted, or mixed.
- **Success check:** How the task result is verified.
- **Reset:** How a clean task state is obtained, if documented.
- **Requirements:** Important setup needs and costs, if documented.
- **License:** License name or `Not stated`.
- **Links:** [Official repository or site](https://example.com) · [Documentation](https://example.com/docs)
- **Last checked:** YYYY-MM-DD.
```

Keep descriptions short and factual. Use canonical links. Do not add rankings, popularity statistics, unsupported performance claims, or duplicate entries. Add a category only when it has at least two meaningful entries.

## Pull requests

Use the [pull-request template](.github/PULL_REQUEST_TEMPLATE.md). Each entry is reviewed manually. GitHub Actions checks Markdown, links, duplicate URLs, and required fields; passing checks do not guarantee acceptance or prove that an environment works.
