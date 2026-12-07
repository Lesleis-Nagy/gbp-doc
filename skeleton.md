<!--
============================================================================
SKELETON DRAFT v0.3 (Markdown): Git best practices for research software
Decisions recorded from interviews (2026-11-10)
Round 1
* Primary reader: researchers who write code without software training.
  Secondary: RSEs, PhD students/postdocs, group leads (lighter coverage,
  via "Going further" and "For group leads" boxes).
* Tone: voluntary best practice ("we suggest", "consider"), not policy.
* No prior Git knowledge assumed.  Part I covers the basics.
* Hosting-platform neutral (GitHub and GitLab named side by side).
* Workflows: present options with trade-offs; readers choose.
* HPC and shared file systems: out of scope; separate guide later.
Round 2
* Running example: a small Python project ("coolfit", below).
* Command line only; no graphical client (Git Cola dropped 2026-11-18).
* Windows, macOS and Linux covered equally.
* A guide, not a tutorial: no exercises.
* One long page.
* No institution-specific content.
Conventions used in this skeleton
* "AUTHOR:" notes are HTML comments (not rendered): prompts for you.
* "[YOUR TEXT]" marks rendered prose you will write.
* Level tags: [Essential] [Recommended] [Going further].
* Figures are OPTIONAL ASCII sketches; replace with drawings if needed.
* Facts checked 2026-11-10.  Baseline: Git 2.56.0.
* Markdown version converted from the rST skeleton (GitHub-flavoured Markdown).
============================================================================
-->

# Git Best Practices for Research Software

| | |
|---|---|
| **Author** | Lesleis Nagy |
| **Version** | 0.3 (skeleton) |
| **Date** | 2026-11-10 |
| **Git baseline** | 2.56.0 |
| **Status** | Draft – structure and references only |

## Contents

- [About this guide](#about-this-guide)
  - [Who this guide is for](#who-this-guide-is-for)
  - [How this guide is organised](#how-this-guide-is-organised)
  - [Conventions](#conventions)
  - [The running example: coolfit](#the-running-example-coolfit)
  - [The tools: command line](#the-tools-command-line)
  - [Git version](#git-version)
- [Why use version control in research](#why-use-version-control-in-research)
  - [Key points](#key-points)
  - [What Git is and is not](#what-git-is-and-is-not)
- [Part I – Git basics](#part-i--git-basics)
  - [Installing Git](#installing-git)
  - [First-time setup](#first-time-setup)
  - [The core idea: snapshots](#the-core-idea-snapshots)
  - [The three areas](#the-three-areas)
  - [Starting the coolfit repository](#starting-the-coolfit-repository)
  - [Looking at changes and history](#looking-at-changes-and-history)
  - [Ignoring files](#ignoring-files)
  - [Undoing things: the basics](#undoing-things-the-basics)
  - [Branches](#branches)
  - [Remotes and hosting platforms](#remotes-and-hosting-platforms)
  - [A typical day](#a-typical-day)
- [Part II – Good practice for your own projects](#part-ii--good-practice-for-your-own-projects)
  - [Setting up a repository well](#setting-up-a-repository-well)
  - [Making good commits](#making-good-commits)
  - [Writing commit messages](#writing-commit-messages)
  - [Branching for your own work](#branching-for-your-own-work)
  - [Notebooks, data and large files](#notebooks-data-and-large-files)
  - [Keeping secrets out of Git](#keeping-secrets-out-of-git)
  - [Linking code to results](#linking-code-to-results)
  - [Recovering from mistakes](#recovering-from-mistakes)
  - [Configuration worth knowing](#configuration-worth-knowing)
- [Part III – Working with others and publishing](#part-iii--working-with-others-and-publishing)
  - [Collaborating through a hosting platform](#collaborating-through-a-hosting-platform)
  - [Shared repository or forks](#shared-repository-or-forks)
  - [Choosing a branching workflow](#choosing-a-branching-workflow)
  - [Bringing work together: merge, rebase, squash](#bringing-work-together-merge-rebase-squash)
  - [Resolving conflicts](#resolving-conflicts)
  - [Reviewing code](#reviewing-code)
  - [Automating checks](#automating-checks)
  - [Releases and versions](#releases-and-versions)
  - [Making software citable](#making-software-citable)
  - [Handover and ownership](#handover-and-ownership)
- [Looking ahead: Git 3.0](#looking-ahead-git-30)
- [Out of scope: HPC and shared file systems](#out-of-scope-hpc-and-shared-file-systems)
- [Appendices](#appendices)
  - [Quick reference](#quick-reference)
  - [Repository checklist](#repository-checklist)
  - [Example files for coolfit](#example-files-for-coolfit)
  - [Glossary](#glossary)
  - [Further reading](#further-reading)


## About this guide

<!--
AUTHOR: One paragraph. Why this guide exists. Who it is for.
Stress: no prior Git knowledge needed; practices are suggestions.
-->

[YOUR TEXT]

### Who this guide is for

- **Main reader:** researchers who write code but have had no formal software training.
- **Also useful for:** PhD students and postdocs starting to collaborate; research software engineers ("Going further" boxes); group leads ("For group leads" boxes).

### How this guide is organised

- **Part I – Git basics:** concepts and everyday commands.
- **Part II – Your own projects:** good habits for a single-person project.
- **Part III – Working with others and publishing.**
- Level tags:
  - **[Essential]** – worth doing from day one.
  - **[Recommended]** – worth adopting as a project grows.
  - **[Going further]** – for RSEs and larger projects.
- These are suggestions, not rules. Sections explain trade-offs so you can decide.

<!--
AUTHOR: Reusable box styles:
-->

### Conventions

- `$ command` – type in a terminal; do not type the `$`.
- `<placeholder>` – replace with your own value.
- Commands work the same in Git Bash, PowerShell, macOS Terminal and Linux shells unless an "On Windows" box says otherwise.
- "Hosting platform" means GitHub, GitLab or similar.
- "Pull/merge request" covers GitHub's *pull request* and GitLab's *merge request*.

### The running example: `coolfit`

<!--
AUTHOR: One small, believable research project used in every section.
Suggested: fit Newton's law of cooling to temperature measurements.
Physics is simple, so readers focus on Git.  Rename if you prefer.
-->

[YOUR TEXT – one-paragraph description of the project.]

``` text
coolfit/
├── README.md
├── LICENSE
├── CITATION.cff
├── pyproject.toml
├── .gitignore
├── .gitattributes
├── src/
│   └── coolfit/
│       ├── __init__.py
│       ├── model.py        # cooling model
│       └── fit.py          # parameter fitting
├── tests/
│   └── test_model.py
├── scripts/
│   └── run_fit.py          # produces results
├── notebooks/
│   └── explore.ipynb
├── data/
│   ├── README.md           # where raw data lives; not the data itself
│   └── sample.csv          # small example input
└── results/                # ignored by Git
```

- `src/` layout: [Python Packaging User Guide: src layout vs flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/).
- `pyproject.toml`: [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/).
- Tests with [pytest](https://docs.pytest.org/en/stable/).
- Wider Python project guidance: [Scientific Python Development Guide](https://learn.scientific-python.org/development/).

<!--
AUTHOR: Story arc across the guide (one step per section):
  1. Create the repository and first commit (Part I).
  2. Ignore results/ and caches (Part I).
  3. Branch to try a different fitting method (Part I / II).
  4. Strip notebook outputs (Part II).
  5. Record commit ID in each results file (Part II).
  6. Push to a hosting platform (Part I).
  7. A colleague opens a pull/merge request; conflict in model.py (III).
  8. Tag v1.0.0 for a paper; CITATION.cff; DOI (III).
-->

### The tools: command line

- Every action is shown on the **command line** only; it is universally available.
- Graphical clients are not covered. Most call the command-line tools underneath, so the command line carries over to them.
- List of clients: [git-scm.com GUI list](https://git-scm.com/downloads/guis).

### Git version

- Checked against Git 2.56.0, released 28 September 2026 ([GitHub: Highlights from Git 2.56](https://github.blog/open-source/git/highlights-from-git-2-56/)).
- Check yours: `git --version`.
- Features needing a recent Git are marked with the version that added them.
- Git 3.0 will change some defaults. See [Looking ahead: Git 3.0](#looking-ahead-git-3.0).

## Why use version control in research

**[Essential]**

<!--
AUTHOR: Short argument.  A relatable failure works well:
"fit_final_v3_REALLY_final.py"; a lost working version before a
deadline; a reviewer asking which code produced Figure 4.
-->

[YOUR TEXT]

**Figure – The "final_v3" folder versus one tracked history** (ASCII sketch; redraw if needed)

```text
  WITHOUT VERSION CONTROL                 WITH GIT
  -----------------------                 --------
  coolfit/                                coolfit/
  ├── fit.py                              └── fit.py      (one file)
  ├── fit_v2.py
  ├── fit_v2_fixed.py                     history:
  ├── fit_final.py                          a1f3c9  Add cooling model
  ├── fit_final_v3.py                       b72e10  Fix unit conversion
  └── fit_final_v3_REALLY_final.py          c9d4e2  Use weighted fit
                                            d05b7a  Tidy plotting
  Which one made Figure 4?                         ^
                                                   └── tag: paper-v1
```

### Key points

- Version control records what changed, when, by whom and why ([The Turing Way: Version Control](https://book.the-turing-way.org/reproducible-research/vcs/)).
- Tracking changes is one of the "good enough" practices any researcher can adopt ([Wilson et al. 2017, PLOS Comput Biol](https://doi.org/10.1371/journal.pcbi.1005510)).
- FAIR principles for research software ask for persistent identifiers, metadata and clear licences ([FAIR4RS Principles v1.0](https://doi.org/10.15497/RDA00068); [Barker et al. 2022](https://doi.org/10.1038/s41597-022-01710-x)).

### What Git is and is not

- **Git:** a program on your computer that records snapshots of a project.
- **Hosting platform:** a website that stores a copy and adds collaboration features.
- **Git GUI:** a window onto Git; it runs Git for you.
- Git is not a backup until you push to a remote.
- Git is not designed for large data files (see [Notebooks, data and large files](#notebooks-data-and-large-files)).

> **For group leads**
>
> [YOUR TEXT – group-wide habits: turnover, handover, papers.]

## Part I – Git basics

<!--
AUTHOR: Each subsection: concept in 2–4 lines; command-line block;
"On Windows" box only where behaviour differs.
Recommended ordering follows Software Carpentry:
https://swcarpentry.github.io/git-novice/
-->

### Installing Git

**[Essential]**

| System | Git |
|----|----|
| Windows | [Git for Windows](https://gitforwindows.org/) (includes Git Bash and Git Credential Manager) |
| macOS | Xcode Command Line Tools, or Homebrew `brew install git` |
| Linux | Distribution package (e.g. `apt install git`, `dnf install git`) |

- Official Git downloads: [git-scm.com/downloads](https://git-scm.com/downloads).
- Python itself: [link to your preferred Python install route].

> **On Windows**
>
> - Git Bash or PowerShell: [your recommendation].

### First-time setup

**[Essential]**

``` console
$ git config --global user.name "<Your Name>"
$ git config --global user.email "<you@example.org>"
$ git config --global init.defaultBranch main
$ git config --global core.editor "<editor command>"
```

- `init.defaultBranch main` matches the planned Git 3.0 default.
- Settings live in a per-user file ([Pro Git: Git Configuration](https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration)).

> **On Windows**
>
> - Line endings: Windows uses CRLF; macOS and Linux use LF. Prefer a `.gitattributes` file in the repository over per-machine settings ([GitHub Docs: Configuring Git to handle line endings](https://docs.github.com/en/get-started/git-basics/configuring-git-to-handle-line-endings); applies on any platform).

### The core idea: snapshots

**[Essential]**

- A **repository** is a project folder plus its history.
- A **commit** is a saved snapshot of the whole project, with a message.
- Each commit points back to the one before, forming a history.

**Figure – Commits as snapshots, each pointing back to its parent** (ASCII sketch; redraw if needed)

```text
   older                                              newer
   +-----------+     +-----------+     +-----------+     +-----------+
   |  a1f3c9   |<----|  b72e10   |<----|  c9d4e2   |<----|  d05b7a   |
   | Add model |     | Fix units |     | Weighted  |     | Tidy plot |
   +-----------+     +-----------+     |    fit    |     +-----------+
                                       +-----------+           ^
                                                               |
                                                        main, HEAD
   Each box = a full snapshot of coolfit/ + message + author + date.
   Arrows point from a commit to its parent.
```

### The three areas

**[Essential]**

- **Working tree** – the files you edit.
- **Staging area (index)** – changes chosen for the next commit.
- **History** – committed snapshots.

**Figure – Working tree, staging area and history** (ASCII sketch; redraw if needed)

```text
   +----------------+   git add      +----------------+   git commit   +----------------+
   |  WORKING TREE  | -------------> |  STAGING AREA  | -------------> |    HISTORY     |
   |                |                |    (index)     |                |  (repository)  |
   |  files you     |                |  changes for   |                |  saved         |
   |  edit          | <------------- |  next commit   |                |  snapshots     |
   +----------------+  git restore   +----------------+                +----------------+
          ^             --staged                                               |
          |                                                                    |
          +--------------------------------------------------------------------+
                         git restore <file>  (copy back from history)
```

### Starting the `coolfit` repository

**[Essential]**

``` console
$ cd coolfit
$ git init
$ git status
$ git add src/coolfit/model.py
$ git commit -m "Add Newton cooling model"
$ git log --oneline
```

- References: [Pro Git: Getting a Git Repository](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository); [Software Carpentry: Tracking Changes](https://swcarpentry.github.io/git-novice/04-changes.html).

### Looking at changes and history

**[Essential]**

- `git status` – what has changed.
- `git diff` / `git diff --staged` – unstaged / staged changes.
- `git log` – history; `git show <commit>` – one commit.
- Commit IDs are long hexadecimal names; a short prefix usually suffices.

### Ignoring files

**[Essential]**

- `.gitignore` lists files Git should not track.
- For `coolfit`: `results/`, `__pycache__/`, `.venv/`, `.ipynb_checkpoints/`, local config with secrets.
- Python template: [github/gitignore – Python.gitignore](https://github.com/github/gitignore/blob/main/Python.gitignore) (works on any platform).
- Reference: [gitignore docs](https://git-scm.com/docs/gitignore).

``` text
# .gitignore (excerpt – extend from the template)
results/
__pycache__/
.venv/
.ipynb_checkpoints/
```

### Undoing things: the basics

**[Essential]**

| I want to… | Command |
|----|----|
| Throw away edits to a file | `git restore <file>` |
| Unstage a file | `git restore --staged <file>` |
| Fix the last commit (not yet shared) | `git commit --amend` |
| Undo a commit already shared | `git revert <commit>` |

- `git switch` and `git restore` (Git 2.23+) replace the overloaded `git checkout` for everyday use ([git-switch](https://git-scm.com/docs/git-switch); [git-restore](https://git-scm.com/docs/git-restore)).
- More recipes: [Recovering from mistakes](#recovering-from-mistakes).

### Branches

**[Essential]**

- A branch is a named line of work.
- `coolfit` example: try a weighted least-squares fit on a branch.

``` console
$ git switch -c try-weighted-fit
$ # ... edit src/coolfit/fit.py, commit ...
$ git switch main
$ git merge try-weighted-fit
```

- Visual explainer: [Learn Git Branching](https://learngitbranching.js.org/).

**Figure – A branch that splits off main and merges back** (ASCII sketch; redraw if needed)

```text
                         try-weighted-fit
                     +----o--------o----+
                    /    e1        e2    \
   main  o-----o---o-----------------------M----->
         a     b   c                       ^
                                           |
                             git merge try-weighted-fit

   o = commit     M = merge commit (two parents: c-line and e2)
```

### Remotes and hosting platforms

**[Essential]**

- A **remote** is a copy elsewhere, usually on a hosting platform; the default name is `origin`.
- `git clone <url>` – copy an existing repository.
- `git push` – send commits; `git pull` – fetch and integrate; `git fetch` – fetch only.

``` console
$ git remote add origin <url-from-hosting-platform>
$ git push -u origin main
```

#### Authentication

- HTTPS with a credential helper, or SSH keys.
- Git for Windows bundles [Git Credential Manager](https://github.com/git-ecosystem/git-credential-manager); it also runs on macOS and Linux.
- Platform docs for keys and tokens: [GitHub link] / [GitLab link].

> **On Windows**
>
> - Keep repositories on a local drive; Git can misbehave on network (Samba) shares and leave `.git/index.lock` behind. [Source needed.]

**Figure – Your computer and a hosting platform** (ASCII sketch; redraw if needed)

```text
   +---------------------------+                    +---------------------------+
   |      YOUR COMPUTER        |     git push       |     HOSTING PLATFORM      |
   |                           | -----------------> |   (GitHub, GitLab, ...)   |
   |  coolfit/  (working tree) |                    |                           |
   |  .git/     (full history) | <----------------- |  remote "origin"          |
   |                           |  git pull / fetch  |  (full history)           |
   +---------------------------+                    +---------------------------+
                ^                                                |
                |                git clone <url>                 |
                +------------------------------------------------+
                          (first copy onto a new machine)
```

### A typical day

**[Essential]**

``` console
$ git pull
$ # ... edit files, run tests ...
$ git status
$ git add <files>
$ git commit
$ git push
```

## Part II – Good practice for your own projects

### Setting up a repository well

**[Essential]**

[YOUR TEXT]

- Start from the `coolfit` layout above.
- Track: source, tests, docs, `pyproject.toml`, small example inputs.
- Do not track: results, generated files, large or raw data, credentials, editor settings, virtual environments ([The Turing Way: Checklist](https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/)).
- Add a `README.md` and `LICENSE` from the first commit.

`.gitattributes` for mixed operating systems:

``` text
* text=auto
*.py  text eol=lf
*.sh  text eol=lf
*.bat text eol=crlf
*.png binary
```

- Reference: [gitattributes docs](https://git-scm.com/docs/gitattributes).

<!--
AUTHOR: Check the eol choices against your Windows users' editors.
-->

> **Going further**
>
> - `CHANGELOG.md`, `CONTRIBUTING.md`.
> - Per-file licence metadata with [REUSE](https://reuse.software/).

### Making good commits

**[Essential]**

[YOUR TEXT]

- One logical change per commit.
- Commit small and often.
- Stage part of a file: `git add -p`. **[Recommended]**
- Each commit should run and pass tests; this makes `git bisect` useful.

### Writing commit messages

**[Essential]**

- Short summary (~50 characters), imperative mood ("Add", "Fix").
- Blank line, then a body explaining *why* ([Chris Beams, "How to Write a Git Commit Message"](https://cbea.ms/git-commit/); [The Turing Way checklist](https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/)).

`coolfit` example (replace with your own):

``` text
Use weighted least squares in cooling fit

<Why: measurement error grows at low temperature.>
<Effect: fitted k changes from … to … on sample.csv.>
```

| Style | Example | Trade-off |
|----|----|----|
| Free-form (Beams rules) | `Fix unit conversion in cooling model` | Easy; no tooling |
| [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) | `fix(model): correct unit conversion` | Enables automatic changelogs; more to learn |

**Message styles – choose one**

- Research tip: say when a change alters numerical results.
- `Co-authored-by:` trailer for shared credit. **[Recommended]**

### Branching for your own work

**[Recommended]**

- Branch to try an idea without breaking working code.
- Delete branches you no longer need.
- Mark important states (e.g. "results for draft 1") with a tag.
- **[Going further]** `git worktree` checks out two branches side by side, e.g. to compare fits ([git-worktree docs](https://git-scm.com/docs/git-worktree)).

### Notebooks, data and large files

**[Essential]** (notebooks, data basics) / **[Going further]** (tools)

[YOUR TEXT]

#### Jupyter notebooks

- Outputs make diffs noisy and can leak data.
- Strip outputs on commit with [nbstripout](https://github.com/kynan/nbstripout) (`nbstripout --install`).
- The filter is set per clone; each person must run the install.
- Alternatives: [Jupytext](https://jupytext.readthedocs.io/) (pair notebooks with `.py` files); [nbdime](https://nbdime.readthedocs.io/) (notebook-aware diff and merge).
- `coolfit`: keep logic in `src/`; notebooks only import and plot.

#### Data

- Keep raw data unchanged and backed up; record processing steps in code ([Wilson et al. 2017](https://doi.org/10.1371/journal.pcbi.1005510)).
- Plain Git handles large files poorly; use a dedicated tool ([The Turing Way: Version Control for Data](https://book.the-turing-way.org/reproducible-research/vcs/vcs-data/)).
- `coolfit`: track `data/sample.csv`; describe the full dataset's location in `data/README.md`.

| Tool | Model | Notes |
|----|----|----|
| [Git LFS](https://git-lfs.com/) | Pointer files + LFS storage | Supported by major platforms; storage quotas |
| [git-annex](https://git-annex.branchable.com/) | Links + many storage back ends | Basis of DataLad |
| [DataLad](https://www.datalad.org/) | Datasets as nested repositories | Strong provenance |
| [DVC](https://dvc.org/) | Pointer files + remote storage + pipelines | Common in machine learning |

**Large-file and data tools**

<!--
AUTHOR: Give criteria for choosing (size, storage location, team skills)
rather than a single recommendation.  Check Windows support for each.
-->

### Keeping secrets out of Git

**[Essential]**

- Never commit passwords, tokens, personal data or restricted data.
- Keep secrets in ignored local files or environment configuration.
- **[Recommended]** Scan automatically with hooks or CI, e.g. [gitleaks](https://github.com/gitleaks/gitleaks).

If a secret is committed:

1.  Revoke or rotate it first. This may be enough on its own.
2.  To purge history: `git-filter-repo --sensitive-data-removal` (needs git-filter-repo 2.47 or later).
3.  Tell collaborators; old copies may survive in clones, forks and cached views.

Source: [GitHub Docs: Removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) (the steps apply on any platform).

- Report personal-data incidents through your organisation's usual route.

### Linking code to results

**[Essential]**

<!--
AUTHOR: Most research-specific section.  Your voice matters most.
-->

[YOUR TEXT]

- Save the commit ID with every result: `git rev-parse HEAD` or `git describe --always --dirty`.
- Flag results produced from uncommitted ("dirty") code.
- Record the Python environment (lock file or `requirements.txt`; container image if used).
- Tag the exact state used for a paper.

Sketch – `scripts/run_fit.py` writes a provenance header (verify before use):

``` python
import subprocess

def code_version() -> str:
    """Return `git describe` output, e.g. 'v1.0.0-3-gabc1234-dirty'."""
    return subprocess.run(
        ["git", "describe", "--always", "--dirty", "--tags"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()

# Write code_version() into every results file header.
```

> **Going further**
>
> - Derive the package version from Git tags with [setuptools-scm](https://pypi.org/project/setuptools-scm/), so installed copies also know their version.

**Figure – From a tagged commit to a figure in a paper** (ASCII sketch; redraw if needed)

```text
   +---------------+      +----------------+      +---------------------+      +-------------+
   |  commit       |      |  run           |      |  results file       |      |  paper      |
   |  d05b7a       | ---> |  scripts/      | ---> |  results/fit.csv    | ---> |  Figure 4   |
   |  tag v1.0.0   |      |  run_fit.py    |      |                     |      |             |
   +---------------+      +----------------+      |  code_version:      |      |  "coolfit   |
                                  ^               |   v1.0.0            |      |  v1.0.0,    |
                                  |               |  commit: d05b7a...  |      |  DOI: ..."  |
                          environment file        |  environment: ...   |      +-------------+
                          (Python versions)       +---------------------+
```

### Recovering from mistakes

**[Recommended]**

[YOUR TEXT]

| Situation | Tool |
|----|----|
| "I lost a commit" | `git reflog` |
| Move a branch back (not yet shared) | `git reset` |
| Find the commit that changed a result | `git bisect` ([docs](https://git-scm.com/docs/git-bisect)) |
| Plain-language recipes | [Oh Shit, Git!?!](https://ohshitgit.com/) |

<!--
AUTHOR: Worked example: ``coolfit`` fitted k changed between v1.0.0 and
main; bisect with a pytest check.
-->

### Configuration worth knowing

**[Going further]**

- `pull.ff = only` or `pull.rebase = true` (pick one; explain).
- `merge.conflictStyle = zdiff3`. [Verify version; include?]
- `rerere.enabled = true`.
- Separate work/personal identities with `[includeIf "gitdir:…"]`; Git 2.56 adds a worktree-location condition ([Git 2.56 release notes summary](https://whatsnew.fyi/product/git)).
- Commit signing with SSH keys (Git 2.34+): `gpg.format = ssh`, `user.signingkey`, `commit.gpgsign` ([GitHub Docs: signing key](https://docs.github.com/en/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key); [GitLab Docs: SSH signing](https://docs.gitlab.com/user/project/repository/signed_commits/ssh/)).

## Part III – Working with others and publishing

### Collaborating through a hosting platform

**[Essential]**

[YOUR TEXT]

- Issues: discuss a change before writing it.
- Pull/merge requests: propose a change, explain what and why, get review ([The Turing Way checklist](https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/)).
- Platform docs: [GitHub pull requests](https://docs.github.com/en/pull-requests); [GitLab merge requests](https://docs.gitlab.com/user/project/merge_requests/).

| Concept         | GitHub           | GitLab           |
|-----------------|------------------|------------------|
| Proposed change | Pull request     | Merge request    |
| Your own copy   | Fork             | Fork             |
| Locked branch   | Protected branch | Protected branch |
| Automation      | GitHub Actions   | GitLab CI/CD     |

**Terms across platforms**

**Figure – A colleague's change via pull/merge request** (ASCII sketch; redraw if needed)

```text
   colleague                         hosting platform                    main
   ---------                         ----------------                    ----
   git switch -c fix-ambient
   edit model.py, commit
   git push origin fix-ambient  -->  branch fix-ambient
                                     open pull/merge request
                                       |
                                       +--> automated checks (tests)
                                       +--> review comments  <--+
                                       |                        |
                                     changes requested? --yes---+
                                       | no
                                       v
                                     merge  ---------------------------->  o  (updated)
                                     delete branch
```

### Shared repository or forks

**[Recommended]**

- Shared repository: group members push branches to one place.
- Forks: outside contributors work in their own copy.
- [YOUR TEXT – trade-offs]

### Choosing a branching workflow

**[Recommended]**

<!--
AUTHOR: Present options neutrally; give questions that help choose.
-->

[YOUR TEXT]

| Workflow | Shape | Strengths | Costs |
|----|----|----|----|
| Single branch | Everyone commits to `main` | Simplest | Easy to break shared code |
| Short-lived feature branches (e.g. "GitHub flow") | `main` + branches merged by pull/merge request | Review before merge; simple | Needs a review habit |
| Trunk-based development | Integrate into `main` at least daily | Few conflicts | Needs good automated tests |
| git-flow | `main` + `develop` + feature/release/hotfix | Supports several maintained versions | More branches and steps |

Evidence and context:

- Trunk-based development keeps branches to a couple of days at most ([trunkbaseddevelopment.com](https://trunkbaseddevelopment.com/short-lived-feature-branches/)).
- DORA links better delivery to three or fewer active branches and daily merging ([DORA: Trunk-based development](https://dora.dev/capabilities/trunk-based-development/)).
- git-flow's author added a 2020 note: prefer a simpler workflow for continuously delivered software; git-flow suits software with several versions in use ([Driessen, "A successful Git branching model"](https://nvie.com/posts/a-successful-git-branching-model/)).

Questions to help choose:

- How many people commit?
- Are there automated tests?
- Do you support old versions (e.g. one cited in a paper)?
- Who reviews changes?
- [YOUR QUESTIONS]

**Figure – Four branching workflows** (ASCII sketch; redraw if needed)

```text
   1. SINGLE BRANCH
      main   o---o---o---o---o---o--->

   2. SHORT-LIVED FEATURE BRANCHES ("GitHub flow")
      feature      o---o         o---o
                  /     \       /     \
      main   o---o-------M-----o-------M--->      (merge via pull/merge request)

   3. TRUNK-BASED DEVELOPMENT
      tiny branches  o     o     o
                    / \   / \   / \
      main   o---o-o---M-o---M-o---M---o--->      (integrate at least daily)

   4. GIT-FLOW
      main     o-------------------M-----------M--->   (releases, tagged)
                \                 / \         /
      release    \           o---o   \       /
                  \         /         \     /
      develop      o---o---o---M-------M---o---->
                        \     /
      feature            o---o
      (hotfix branches start from main and merge into main and develop)
```

### Bringing work together: merge, rebase, squash

**[Recommended]**

| Strategy | Effect on history | Trade-off |
|----|----|----|
| Merge commit | Keeps the branch shape | Full record; busier history |
| Rebase, then fast-forward | Straight line | Clean history; rewrites commits |
| Squash merge | One commit per pull/merge request | Tidy; loses step-by-step detail |

- Do not rewrite history others have already pulled.
- If you must force-push your own branch: `git push --force-with-lease`.

**Figure – The same work integrated by merge, rebase and squash** (ASCII sketch; redraw if needed)

```text
   BEFORE
      feature        x---y
                    /
      main   a---b---c---d

   MERGE COMMIT                         REBASE, THEN FAST-FORWARD
      feature        x---y                 main   a---b---c---d---x'--y'
                    /     \
      main   a---b---c---d---M             x', y' are NEW commits (new IDs)
                                           with the same changes as x, y

   SQUASH MERGE
      main   a---b---c---d---S             S = x + y combined into one commit
```

### Resolving conflicts

**[Essential]**

- A conflict means two changes touched the same lines. It is normal.
- `coolfit` example: two people change the default ambient temperature in `model.py`.
- Read both sides before choosing ([The Turing Way checklist](https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/)).
- Git 2.56 adds `git add --resolved`: stages resolved files only and stops if conflict markers remain ([Git 2.56 release notes summary](https://whatsnew.fyi/product/git)).

### Reviewing code

**[Recommended]**

[YOUR TEXT]

- Keep pull/merge requests small.
- Review the science, not just the style: units, tolerances, edge cases.
- [Reviewer checklist]

### Automating checks

**[Recommended]** / **[Going further]**

- Local hooks with [pre-commit](https://pre-commit.com/): formatting, large-file checks, secret scanning, nbstripout.
- Continuous integration (GitHub Actions, GitLab CI/CD): run `pytest` on every pull/merge request, ideally on Windows, macOS and Linux.
- Protected `main`: require review and passing checks ([GitHub: protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches); [GitLab: protected branches](https://docs.gitlab.com/user/project/repository/branches/protected/)).

**Figure – From commit to merge with automated checks** (ASCII sketch; redraw if needed)

```text
   +--------+    +-------------+    +------+    +---------------+    +--------+    +-------+
   | commit | -> | local hooks | -> | push | -> | CI checks     | -> | review | -> | merge |
   |        |    | (pre-commit)|    |      |    | pytest on     |    |        |    | into  |
   |        |    | format,     |    |      |    | Win/mac/Linux |    |        |    | main  |
   |        |    | secrets,    |    |      |    +---------------+    +--------+    +-------+
   |        |    | nbstripout  |    |      |          | fail              | changes
   +--------+    +-------------+    +------+          v                   v requested
        ^                                       fix and push again <------+
        +-----------------------------------------------+
```

### Releases and versions

**[Recommended]**

- A release is a tagged commit: `git tag -a v1.0.0 -m "Version used in <paper>"`, then `git push origin v1.0.0`.
- Version schemes: [Semantic Versioning](https://semver.org/) or [Calendar Versioning](https://calver.org/).
- Changelog: [Keep a Changelog](https://keepachangelog.com/en/2.0.0/).

<!--
AUTHOR: Verify Keep a Changelog 2.0.0 details.  One secondary source
says it was published June 2026 and no longer requires SemVer
(https://www.releasepad.io/blog/keep-a-changelog/).
-->

### Making software citable

**[Recommended]**

- `CITATION.cff` in the repository root: plain-text citation metadata ([Citation File Format](https://github.com/citation-file-format/citation-file-format)).
- GitHub shows a "Cite this repository" link from it ([GitHub Docs: About CITATION files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)).
- Zenodo can archive releases and mint DOIs; it has a GitHub integration and accepts manual software uploads ([Zenodo Help: GitHub and Software](https://help.zenodo.org/docs/github/)).
- If `.zenodo.json` exists, Zenodo ignores `CITATION.cff` metadata ([Zenodo Help: CITATION.cff](https://help.zenodo.org/docs/github/describe-software/citation-file/)).
- [Software Heritage](https://www.softwareheritage.org/) archives public repositories from any platform.

<!--
AUTHOR: GitLab route to a DOI (manual upload, CI tooling, other
archives).  Check current options before writing.
-->

**Figure – From tag to citable DOI** (ASCII sketch; redraw if needed)

```text
   +-------------+     +---------------+     +-------------------+     +------------+     +-------------+
   | git tag -a  | --> | release on    | --> | archive           | --> | DOI        | --> | cited in    |
   | v1.0.0      |     | hosting       |     | (e.g. Zenodo,     |     | 10.5281/   |     | paper       |
   | git push    |     | platform      |     |  Software         |     | zenodo.... |     |             |
   | origin      |     |               |     |  Heritage)        |     |            |     |             |
   | v1.0.0      |     +---------------+     +-------------------+     +------------+     +-------------+
   +-------------+             ^
                               |
                       CITATION.cff supplies
                       authors, title, version
```

### Handover and ownership

**[Recommended]**

> **For group leads**
>
> - Keep repositories in a group or organisation account, not a personal one.
> - Plan access when people join and leave.
> - [YOUR TEXT]

## Looking ahead: Git 3.0

**[Going further]**

Planned defaults for **new** repositories and builds; existing repositories keep working:

- SHA-256 object IDs.
- `reftable` reference storage.
- `main` as the initial branch.
- Rust required to build Git.
- `safe.bareRepository = explicit`.

Schedule discussed at the contributor summit: 2.98 in December 2026, then 2.99 and 3.0 together in spring 2027 ([GitLab: What's new in Git 2.56.0](https://about.gitlab.com/blog/whats-new-in-git-2-56-0/)). Git's own document says there is no fixed date yet ([Git BreakingChanges](https://github.com/git/git/blob/master/Documentation/BreakingChanges.adoc)).

- `init.defaultBranch` is already set in [First-time setup](#first-time-setup).
- Check platform support before creating SHA-256 repositories.

## Out of scope: HPC and shared file systems

Git on HPC clusters and shared file systems will be covered in a separate guide. [Link when available.]

<!--
AUTHOR: Parked topics: clone location and storage, safe.directory, SSH
agent forwarding, partial clone and sparse checkout, old system Git via
modules, offline compute nodes, laptop ⇄ platform ⇄ cluster workflow.
-->

## Appendices

### Quick reference

| Task | Command |
|----|----|
| See what changed | `git status`, `git diff` |
| Stage | `git add <file>` |
| Commit | `git commit` |
| History | `git log --oneline --graph` |
| New branch | `git switch -c <name>` |
| Push / pull / fetch | `git push` / `git pull` / `git fetch` |
| [YOUR ROWS] |  |

### Repository checklist

- [ ] README: what, why, how to run
- [ ] LICENSE
- [ ] `.gitignore` and `.gitattributes`
- [ ] CITATION.cff
- [ ] No secrets or large data committed
- [ ] Notebook outputs stripped
- [ ] Tests run automatically
- [ ] Results record the commit ID
- [ ] Releases tagged and archived
- [ ] [YOUR ITEMS]

### Example files for `coolfit`

- `.gitignore` – [full file]
- `.gitattributes` – [full file]
- `.pre-commit-config.yaml` – [example]
- `CITATION.cff` – [example]
- `pyproject.toml` – [example]

### Glossary

<!--
AUTHOR: Short definitions for untrained readers.  Candidates:
repository, commit, staging area, working tree, branch, tag, HEAD,
remote, origin, clone, fork, push, pull, fetch, merge, rebase, conflict,
pull/merge request, hash/commit ID, DOI.
-->

[YOUR TEXT]

### Further reading

- [Software Carpentry: Version Control with Git](https://swcarpentry.github.io/git-novice/)
- [Pro Git (Chacon & Straub)](https://git-scm.com/book/en/v2)
- [Learn Git Branching](https://learngitbranching.js.org/)
- [The Turing Way: Version Control](https://book.the-turing-way.org/reproducible-research/vcs/)
- [Scientific Python Development Guide](https://learn.scientific-python.org/development/)
- [Wilson et al. 2017, "Good enough practices in scientific computing"](https://doi.org/10.1371/journal.pcbi.1005510)
- [Wilson et al. 2014, "Best Practices for Scientific Computing"](https://doi.org/10.1371/journal.pbio.1001745)
- [FAIR4RS Principles](https://doi.org/10.15497/RDA00068)
- [Better Scientific Software (BSSw)](https://bssw.io/)
- [Society of Research Software Engineering](https://society-rse.org/)
- [Git documentation](https://git-scm.com/docs)
