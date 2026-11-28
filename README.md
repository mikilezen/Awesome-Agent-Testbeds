# Awesome Agent Testbeds

A carefully curated directory of open, runnable environments where AI agents can perform real tasks and have their results checked.

This is an **awesome list**, not an agent framework or a leaderboard. It focuses on practical details that help you choose and run a testbed: agent actions, interfaces, environment setup, reset behavior, evaluation, requirements, and licensing.

## Choose by task

| If you want to test… | Start with… |
| --- | --- |
| Software changes, debugging, or terminal use | [Coding and terminal](categories/coding-and-terminal.md) |
| Navigation and tasks in websites or web apps | [Browser and web applications](categories/browser-and-web.md) |
| Computer use across desktop applications | [Desktop and operating systems](categories/desktop-and-os.md) |
| Structured tool use across simulated services | [APIs and business workflows](categories/apis-and-workflows.md) |
| Querying or investigating data in a runnable setting | [Data and research work](categories/data-and-research.md) |
| Prompt injection, tool misuse, or security boundaries | [Security and robustness](categories/security-and-robustness.md) |
| Acting in interactive worlds with verifiable outcomes | [Simulation and games](categories/simulation-and-games.md) |

The category pages are being built. Entries will be added only after checking their primary sources; no environment is recommended here until that review is complete.

## Compare environments

Each entry records the interaction method, environment, success check, reset and repeatability, requirements, license, and date last checked when its sources provide that information. Missing details are marked `Not stated`; they are never guessed.

The catalog is intended to include open, documented options with reproducible task material. Setup may involve local dependencies, Docker, a virtual machine, API credentials, hosted services, or notable hardware. Check each entry's requirements before running it. This list does not claim a testbed was executed locally.

## Categories

- [Coding and terminal](categories/coding-and-terminal.md)
- [Browser and web applications](categories/browser-and-web.md)
- [Desktop and operating systems](categories/desktop-and-os.md)
- [APIs and business workflows](categories/apis-and-workflows.md)
- [Data and research work](categories/data-and-research.md)
- [Security and robustness](categories/security-and-robustness.md)
- [Simulation and games](categories/simulation-and-games.md)

Mobile and phone-agent environments are out of scope. General-purpose agents, framework directories without a connected runnable environment, static question-answering datasets, closed products without reproducible tasks, and unverified or unusable projects are also excluded. Runners and adapters may appear in a separate subsection only when they help execute listed testbeds.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for inclusion criteria and the entry format. Start a pull request with the [template](.github/PULL_REQUEST_TEMPLATE.md). Every entry is reviewed by a person; automated checks do not approve entries or claim that an environment works.

## License

The catalog text is dedicated to the public domain under [CC0 1.0](LICENSE). Listed projects keep their own licenses.
