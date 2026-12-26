<div style="text-align: center;">
    <h1>IrisBot</h1>
</div>

![Static Badge](https://img.shields.io/badge/bot_version-2.0.2-red)
![Static Badge](https://img.shields.io/badge/python%20version-3.13.13-blue)
![Discord.py](https://img.shields.io/badge/discord.py-2.7.1-5865F2)
![GitHub License](https://img.shields.io/github/license/hassanpacary/IrisBot)
![Black](https://img.shields.io/badge/code%20style-black-000000)
![isort](https://img.shields.io/badge/imports-isort-1674b1)
![Pylint](https://img.shields.io/badge/linting-pylint-yellowgreen)

## I. Introduction

IrisBot is a bot developed by WBZ Center Discord guild, and is the mascot of our friends
circle. Code is open source, you can use it if you wish !

Iris is also open for all guilds, use it as you wish.

## II. How to install

### Docker

1. Clone the repository ;
2. Copy `.env.template` (dotenv) file, rename it `.env` and fill it ;
3. Run the next commands ;
    - `docker compose up -d --build`
    - `docker compose logs -f`.

### From source

1. Clone the repository ;
2. Copy `.env.template` (dotenv) file, rename it `.env` and fill it ;
3. Init your py venv ;
4. Run `pip install -e .` in your console, from the root of the project ;
5. Execute `main.py`.

## III. How to update

### Docker

1. Run `git pull && docker compose up -d --build`.

### From source

1. Stop the bot ;
2. Run `git pull` ;
3. Run `pip install -e .` from the root, with your venv activated ;
4. Execute `main.py`.

## IV. Reddit Cog using ffmpeg

The reddit cog shells out to [ffmpeg](https://ffmpeg.org/) to merge and compress videos.
The Docker image already includes it. For a source install, install it system-wide and
make sure `ffmpeg` is callable from your `PATH`.

## V. Style guideline and Dev tools

This project follows
the [Black code style](https://black.readthedocs.io/en/stable/the_black_code_style/current_style.html).

**Three tools are used to enforce code quality and consistency :**

- **[Black](https://black.readthedocs.io/)** — automatic code formatter, ensures a
  consistent style across the codebase
- **[isort](https://pycqa.github.io/isort/)** — automatically sorts and groups imports
  following the Black style
  profile
- **[Pylint](https://pylint.readthedocs.io/)** — static code analysis, enforces style
  rules and catches potential errors

## VI. Dev Setup

Install dev tools dependencies from the root of the project :

```bash
pip install -e ".[dev]"
```

Run the tools manually :

```bash
black .       # format all files
isort .       # sort all imports
pylint bot/   # analyse code quality
```

## VII. Version guide

Versions follow the `x.y.z` format. You can find the current version of the bot in the
`pyproject.toml` file.

- **x** — major version, breaking changes or full rework
- **y** — new feature added
- **z** — bug fix or patch

## VIII. Commit guideline

### Structure

```
<type>: <50 char max summary>

<75 char max description or list>
```

### Types

- **feat**
- **fix**
- **chore**
- **docs**
- **refactor**
