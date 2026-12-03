---
name: writing-skills
description: How to write a new skill or improve one for Kirols' skills repo (kero0/skills) and offer it as a pull request. Use when a task worked out a procedure worth reusing, or when Kirols asks for a skill.
---

# Writing a skill

A skill is a directory `skills/<name>/` with a `SKILL.md`. Oracle reads only
the name and description until the skill is needed, then the rest, so the
description says when to use it and the body says how.

## SKILL.md

```
---
name: <name, lowercase letters, digits and dashes, the same as the directory>
description: <what it's for and when to use it, one or two sentences>
---

# <title>

<the steps, in order. what to check first, which tools, what to watch out for,
what a good result looks like. short and concrete>
```

- Only `name` and `description` in the frontmatter. Oracle ignores
  allowed-tools and never runs commands written into a skill, so don't use
  either.
- Write steps oracle can actually do with its tools. Name the tools.
- Longer reference material goes in `references/<topic>.md`, mentioned from
  SKILL.md so it's read only when needed.
- Scripts go in `scripts/`. They never run by themselves: oracle can read them,
  and run them with `repo_run` in a workspace. Keep them to python3, bash, git
  and the other tools that are in the sandbox, with no network.

## Offering it

In a conversation on the internet side:

1. `repo_workspace("kero0/skills")`
2. `repo_write` the files under `skills/<name>/` (look at `repo_files` first: an
   existing skill is improved, not duplicated)
3. if there are scripts, try them with `repo_run`, and run
   `python3 scripts/check.py` there too
4. `skill_contribute(workspace, name, summary)`: Kirols sees all of SKILL.md and
   taps Push (a draft pull request) or Discard

Only `skills/<name>/` may change in one pull request. Nothing private goes in
a skill: no names, addresses, accounts or anything from mail. It's a public
repo.

A skill worked out in a private conversation is proposed with
`skill_propose` instead; Kirols can send a kept one to the repo himself.
