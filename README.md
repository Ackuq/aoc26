# Advent of Code 2026

This repository contains my solutions for [Advent of Code 2026](https://adventofcode.com/2026).

## Development

### Prerequisites

```sh
uv python install
uv sync
```

### Formatting

```sh
uv format
```

### Import sorting

```sh
uv run ruff check --select I --fix
```

### Linting

```sh
uv run ruff check --fix
```

## Running

The following script can be used for running the solution for each day:

```sh
uv run python -m aoc26 --day DAY [--example EXAMPLE] [--strip]
```

For example, if we want to run the solution for day 12, the command would be:

```sh
uv run python -m aoc26 --day 12
```
