****************************************
Git Best Practices for Research Software
****************************************

.. list-table::
   :widths: 30 70

   * - **Author**
     - Lesleis Nagy
   * - **Version**
     - 0.4 (draft)
   * - **Date**
     - 2026-11-18
   * - **Checked against Git**
     - 2.56.0
   * - **Status**
     - Draft – Part I written; Parts II and III in outline

.. contents:: Contents
   :local:
   :depth: 2

.. toctree::
   :hidden:

   git-tutorial

About this guide
================

A lot of research nowadays depends on code written by the researchers
themselves. That code changes continually as a project develops. However,
most researchers who write code have had no formal software training, and
Git, which is the most widely used tool for recording software changes, is rarely taught
alongside the science. In this guide we'll describe how to use Git for research
software, from a first commit to a citable release. No prior knowledge of
Git is assumed.

.. note:: The practices described here are suggestions and not policy: we'll
          explain the trade-offs, where applicable, so that you can decide what best
          suits your project.

Who this guide is for
---------------------

The main reader we have in mind is a researcher who writes code but has had no
formal software training. The guide should also be useful for PhD students and
postdocs who are starting to collaborate, for research software engineers
(RSEs) and for group leads.

How this guide is organised
---------------------------

The guide is split into three parts:

.. table::
    :widths: 20 30 50

    ============ =================================== ==================================================
    **Part I**   Git basics                          introduces concepts and everyday commands.
    **Part II**  Good practice for your own projects describes good habits for a single-person project.
    **Part III** Working with others and publishing  covers collaboration, releases and citation.
    ============ =================================== ==================================================

Each section carries a level tag that indicates when the practice is worth adopting:

=================== ==================================
**[Essential]**     worth doing from day one.
**[Recommended]**   worth adopting as a project grows.
**[Going further]** for RSEs and larger projects.
=================== ==================================

Conventions
-----------

The following conventions are used throughout the guide:

.. list-table::
   :widths: 28 72

   * - ``$ command``
     - is typed in a terminal. Don't type the ``$``.
   * - Lines without ``$``
     - in the same block are what Git prints in reply. Don't type them.
   * - ``$ # ...``
     - is a comment that describes what to do at that point. Don't type it.
   * - ``<placeholder>``
     - is replaced with your own value.
   * - **Bold terms**
     - are defined where they first matter, and are collected in the :ref:`glossary`.

Commands work the same in Git Bash (on Windows), macOS Terminal and Linux shells. Where one
differs on Windows, we say so at that point.

We use GitHub wherever a hosting platform (a website that hosts Git repositories) is needed.
Others, such as GitLab, Bitbucket and Codeberg, work in much the same way, although some names
differ: GitLab, for example, calls a pull request a "merge request".

The running example: ``coolfit``
--------------------------------

The worked examples in this guide use a small Python project called ``coolfit``. It
fits Newton's law of cooling to temperature measurements. We chose this
problem because it's simple, so that you can focus on learning Git and not on
the science. Over the course of the guide we'll:

- create the ``coolfit`` repository (the project folder plus its recorded history) and make
  the first commits (saved snapshots of the project),
- try a different fitting method on a branch (a separate line of work),
- publish the project on a hosting platform,
- merge a colleague's change, and
- tag the version used for a paper (a **tag** is a permanent name for one version).

The layout of the project is as follows:

.. _fig-coolfit-structure:

.. figure:: figures/coolfit-structure-prod.svg
   :alt: Directory structure of the coolfit project
   :width: 100%
   :align: center

   The sample ``coolfit`` directory layout.

The labels in :numref:`fig-coolfit-structure` mark the following:

- (a) is the Python code for the cooling model;
- (b) is the parameter fitting file, which will change often;
- (c) is the script that produces our results;
- (d) holds the raw data. Git records the folder's ``README.md`` and ``sample.csv``, but not
  the raw data placed there;
- (e) is a small sample, so that the scripts can run without the "real" data;
- (f) receives the results. Git doesn't record this folder, because it's built by our Python
  scripts.

For guidance on structuring a Python project in this way, see the
`Scientific Python Development Guide <https://learn.scientific-python.org/development/>`__.

Git command line and version
----------------------------

This guide is written for Git on the command line, since this tool is
available on every system. Additionally, many Git GUIs (graphical programs that
run Git for you) call the command line tools underneath, so what you learn here
carries over to those tools.

The commands in this guide have been checked against Git 2.56.0 (released on
28 September 2026). You need Git 2.28 or later to follow them; :ref:`installing-git`
shows how to check which version you're running. Git 3.0 will change some defaults, which
we describe in :ref:`looking-ahead-git-3`.

Why use version control in research
===================================

**[Essential]**

Most researchers who write code have at some point kept a file with a name similar to
``fit_final_v3_REALLY_final.py``. Copying files is a natural way to keep an earlier version
safe. However, it gives no record of what differs between the copies, and it fails at the
moments that matter: when a working version is lost shortly before a deadline, or when a
reviewer asks which code produced a specific figure.

.. _fig-without-version-control:

.. figure:: figures/without-version-control-prod.svg
   :alt: Directory structure of the coolfit project without version control
   :width: 100%
   :align: center

   The sample ``coolfit`` directory layout without version control.

Version control replaces the folder of copies with one set of files and a
recorded history, in which each state of the project can be named and
recovered.

.. _fig-with-version-control:

.. figure:: figures/with-version-control-prod.svg
   :alt: Directory structure of the coolfit project with version control
   :width: 100%
   :align: center

   The sample ``coolfit`` directory layout with version control.

Notice the contrast between :numref:`fig-without-version-control` and
:numref:`fig-with-version-control`. Without version control we're manually
tracking many files that have similar names (with some kind of ad-hoc
convention). Even if we're disciplined, we can't be quite sure when and why
edits were made. With version control we have one ``fit.py``, and the
repository keeps a history of every change to the project (it even has a "tag"
indicating which publication we tied a version to).

What version control gives you
------------------------------

Version control records what changed, when, by whom and why
(`The Turing Way: Version Control <https://book.the-turing-way.org/reproducible-research/vcs/>`__).
In practice this means that you can:

- return to any earlier state of the project, so that a working version is never lost;
- see exactly what changed between two states, and read why it was changed;
- try an idea without disturbing the code that works;
- tie a result to the exact code that produced it.

Tracking changes is one of the "good enough" practices that any researcher can adopt
(`Wilson et al., 2017 <https://doi.org/10.1371/journal.pcbi.1005510>`__).

What Git is and what it isn't
------------------------------

Three terms are often confused, so we define them here:

- **Git** is a program on your computer that records snapshots of a project.
- A **hosting platform** is a website that stores a copy of the project and adds collaboration
  features.
- A **Git GUI** is a graphical program that runs Git commands for you.

Git isn't a backup until the history is copied to another machine (see
:ref:`remotes-and-hosting-platforms`), since until then the history
exists only on your computer. Git is also not designed for large data files,
but there are ways to mitigate some of the problems with large files (see
:ref:`notebooks-data-and-large-files`).

.. _setting-up-git:

Setting up Git
==============

Carry out the two steps in this section before anything else. They're needed whether you go on
to :doc:`git-tutorial` or straight to Part I.

.. _installing-git:

Installing Git
--------------

**[Essential]**

The route we suggest for installing Git on each operating system is given below.

.. list-table::
   :header-rows: 1
   :widths: 20 80

   * - System
     - Git
   * - Windows
     - `Git for Windows <https://gitforwindows.org/>`__ (includes Git Bash and Git Credential
       Manager)
   * - macOS
     - Xcode Command Line Tools (``xcode-select --install``), or Homebrew ``brew install git``
   * - Linux
     - Distribution package (e.g. ``sudo apt install git``, ``sudo dnf install git``)

The official Git downloads are at `git-scm.com/downloads <https://git-scm.com/downloads>`__.

.. admonition:: On Windows

   Git for Windows installs Git Bash, a terminal in which the commands in this guide work as
   they're written. We suggest that you use it throughout: open it from the Start menu, or
   right-click a folder in File Explorer and choose "Open Git Bash here" (on Windows 11 this is
   under "Show more options").

Once Git is installed, open a terminal and check that it works:

.. code-block:: console

   $ git --version
   git version 2.56.0

The exact text varies by system; on Windows, for example, it ends in ``.windows.1``.

You need version 2.28 or later, because the ``init.defaultBranch`` setting that we use in
:ref:`first-time-setup` was added in that version.

.. _first-time-setup:

First-time setup
----------------

**[Essential]**

Before you make your first commit, you'll need to tell Git who you are, what to call the first
branch of a new repository (a branch is a named line of work; see :ref:`branches`) and which
editor to open for commit messages:

.. code-block:: console

   $ git config --global user.name "<Your Name>"
   $ git config --global user.email "<you@example.org>"
   $ git config --global init.defaultBranch main
   $ git config --global core.editor "<editor command>"
   $ git config --global pull.rebase false

Replace ``<editor command>`` with the command that starts your editor, e.g. ``"code --wait"``
for VS Code, ``"notepad"`` on Windows or ``"nano"`` on macOS and Linux. Git uses this editor
only for commit messages, so a simple one is enough, and it need not be the editor that you
use for your code. If you don't set an editor, Git falls back to a default, which on many
systems is Vim.

We set ``init.defaultBranch main`` since this will be the default in Git 3.0. The last setting
tells ``git pull`` to merge when both you and the remote have new commits; without it, Git
stops and asks you to choose. These
settings live in a per-user file, so you need to make them only once on each computer
(`Pro Git: Git Configuration <https://git-scm.com/book/en/v2/Customizing-Git-Git-Configuration>`__).

.. admonition:: Line endings - Windows vs. everyone else

   Windows ends lines with CRLF, whilst macOS and Linux use LF. We suggest a ``.gitattributes``
   file in the repository in preference to per-machine settings, because it travels with the
   project
   (`GitHub Docs: Configuring Git to handle line endings <https://docs.github.com/en/get-started/git-basics/configuring-git-to-handle-line-endings>`__;
   the advice applies on any platform). The file is shown in
   :ref:`setting-up-a-repository-well`; nothing needs doing now.

Part I – Git basics
===================

Part I is a summary and not a tutorial. It introduces the concepts and the everyday commands
that Parts II and III rely on, and uses ``coolfit`` to illustrate them. The commands are shown
so that you can recognise them; you aren't expected to type them as you read.

If you've never used Git, we suggest that you first work through :doc:`git-tutorial`, which
builds the ``coolfit`` repository step by step in about an hour and shows what Git prints at
each step. A fuller alternative is
`Software Carpentry: Version Control with Git <https://swcarpentry.github.io/git-novice/>`__.

If you already know Git and skip the tutorial, you can clone the finished ``coolfit``
repository instead, which has the history that the tutorial builds:

.. code-block:: console

   $ git clone <url-of-the-coolfit-repository>

The ``origin`` of this clone is our repository, to which you can't push. To publish changes of
your own, fork the repository on the hosting platform first and clone your fork (see Part III).

.. todo::

   The ``coolfit`` repository doesn't exist yet. Create it on a hosting platform with the
   end-of-tutorial history, replace ``<url-of-the-coolfit-repository>`` above with its address,
   and regenerate the commit IDs quoted in this guide and in the tutorial from it.

The core idea: snapshots
------------------------

**[Essential]**

A **repository** is a project folder plus its history. A **commit** is a saved snapshot of the
whole project, with a message that describes it. Each commit points back to the one before,
and together the commits form the history of the project
(:numref:`fig-commits-as-snapshots`).

.. _fig-commits-as-snapshots:

.. figure:: figures/commits-as-snapshots-prod.svg
   :alt: Commits as snapshots, each pointing to its parent.
   :width: 100%
   :align: center

   Commits as snapshots. Each box is a complete snapshot of ``coolfit/`` + *message* + *author* + *date*.
   The arrow directions point from a commit to its parent. The label marks the newest commit
   on the branch ``main``. These are the first three commits of ``coolfit``.

The three areas
---------------

**[Essential]**

Git keeps your work in three areas:

- the **working tree**, which holds the files you edit;
- the **staging area (index)**, which holds the changes chosen for the next commit;
- the **history**, which holds the committed snapshots.

A change moves from the working tree to the staging area with ``git add``, and from the staging
area to the history with ``git commit``.

.. _fig-three-areas:

.. figure:: figures/working-tree-staging-area-and-history-prod.svg
   :alt: The working tree, staging area and history.
   :width: 100%
   :align: center

   The three areas: working tree, staging area and history. Each ``git restore`` arrow starts
   at the area that the file is taken from and ends at the area that it overwrites; the three
   forms are described in :ref:`undoing-things`.

Starting the ``coolfit`` repository
-----------------------------------

**[Essential]**

A folder becomes a repository with ``git init``. Files are then staged with ``git add`` and
recorded with ``git commit``. For ``coolfit``, the first commit was made as follows:

.. code-block:: console

   $ cd coolfit
   $ git init
   $ git add .
   $ git commit -m "Add cooling model, fit and tests"

The ``git init`` command creates a hidden folder called ``.git``, which holds the history. The
command ``git add .`` stages every file in the current folder, and ``git commit`` records the
staged snapshot with a message that describes it. At any point, ``git status`` reports which
files are untracked (present in the folder but not yet recorded by Git), modified or staged.

The ``coolfit`` starting files are available as
:download:`coolfit.zip <downloads/coolfit.zip>`.

.. _looking-at-changes:

Looking at changes and history
------------------------------

**[Essential]**

Four commands show the state of a repository:

- ``git status`` shows what has changed;
- ``git diff`` shows unstaged changes, and ``git diff --staged`` shows staged changes;
- ``git log`` shows the history;
- ``git show <commit>`` shows one commit.

For example, the second commit in ``coolfit`` corrects one line of ``scripts/run_fit.py``, which
passed times in minutes to a fit that expects seconds. Before that change is staged,
``git diff`` prints:

.. code-block:: console

   $ git diff
   diff --git a/scripts/run_fit.py b/scripts/run_fit.py
   index 9a1f231..b5edd02 100644
   --- a/scripts/run_fit.py
   +++ b/scripts/run_fit.py
   @@ -6,7 +6,7 @@ from coolfit.fit import fit_k
    with open("data/sample.csv") as f:
        rows = [(float(r["time_min"]), float(r["temperature_C"])) for r in csv.DictReader(f)]

   -times = [t for t, _ in rows]
   +times = [60 * t for t, _ in rows]  # minutes to seconds
    temps = [temp for _, temp in rows]
    k = fit_k(times, temps)

The line that begins with ``-`` was removed and the line that begins with ``+`` was added. The
other lines are unchanged and are shown for context.

Commit IDs, such as ``ee99785``, are long hexadecimal names, and a short prefix usually
suffices to identify a commit. They're computed from the content, author and date of a commit,
so the IDs in your own repositories will differ from those shown in this guide.

.. _ignoring-files:

Ignoring files
--------------

**[Essential]**

Running code produces files that don't belong in the history, because they can be generated
again from the files that are tracked: results, caches and virtual environments. A file named
``.gitignore`` lists the files that Git shouldn't track
(`gitignore docs <https://git-scm.com/docs/gitignore>`__). For ``coolfit`` it contains:

.. code-block:: text

   results/
   data/*
   !data/README.md
   !data/sample.csv
   __pycache__/
   *.egg-info/
   .venv/
   .ipynb_checkpoints/

The ``data/*`` line ignores everything in ``data/``, and the two lines that begin with ``!``
make exceptions to it, so that ``README.md`` and ``sample.csv`` are still tracked. For your own
projects we suggest that you start from the Python template,
`github/gitignore – Python.gitignore <https://github.com/github/gitignore/blob/main/Python.gitignore>`__,
and add any local configuration that contains secrets. The ``.gitignore`` is itself committed
like any other file.

.. _undoing-things:

Undoing things: the basics
--------------------------

**[Essential]**

Most everyday mistakes can be undone with one of four recipes.

.. list-table::
   :header-rows: 1
   :widths: 30 32 38

   * - I want to…
     - Command
     - What it does
   * - Throw away edits to a file
     - ``git restore <file>``
     - Puts the file back as it was when last staged or committed
   * - Unstage a file
     - ``git restore --staged <file>``
     - Takes the file out of the staging area; your edits are kept
   * - Fix the last commit
     - ``git commit --amend``
     - Replaces the last commit; use it only before you push
   * - Undo an earlier commit
     - ``git revert <commit>``
     - Adds a new commit that reverses the earlier one; safe after you push

.. warning::

   ``git restore <file>`` permanently discards the uncommitted edits to that file. Git can't
   recover them.

:numref:`fig-three-areas` also shows ``git restore --source=HEAD <file>``, which takes the file
from the last commit instead of from the staging area (``HEAD`` is Git's name for the commit
that you're currently on). More recipes are given in
:ref:`recovering-from-mistakes`, and the command is documented in
`git-restore <https://git-scm.com/docs/git-restore>`__.

.. _branches:

Branches
--------

**[Essential]**

A **branch** is a named line of work. In ``coolfit`` we use a branch to try a weighted
least-squares fit, so that ``main`` keeps working whilst we experiment. We create the branch
and switch to it, commit the change there, then switch back to ``main`` and merge:

.. code-block:: console

   $ git switch -c try-weighted-fit
   $ # ... edit src/coolfit/fit.py ...
   $ git add src/coolfit/fit.py
   $ git commit -m "Use weighted least squares in cooling fit"
   $ git switch main
   $ git merge --no-ff try-weighted-fit

Until the merge, the change exists only on the branch: ``fit.py`` on ``main`` is untouched.
When ``git merge`` runs, Git opens your editor with a suggested message for the merge commit.

We pass ``--no-ff`` so that Git records a **merge commit**, as shown in
:numref:`fig-branch-and-merge`. Without it, Git would only move ``main`` forward to the end of
the branch (a **fast-forward**), because ``main`` has no new commits of its own, and no merge
commit would be made. Once a branch is merged you can delete it with
``git branch -d try-weighted-fit``.

.. _fig-branch-and-merge:

.. figure:: figures/branch-and-merge-prod.svg
   :alt: A branch that splits off main and merges back.
   :width: 100%
   :align: center

   A branch that splits off main and merges back. Dots indicate commit points and
   the two coloured lines are two separate branches -- *main* (magenta) and *try-weighted-fit* (orange).
   The ringed dot (*040ab27*) is the merge commit that joins *try-weighted-fit* back into *main*.

Branches are useful even when you work alone: use one to try an idea without breaking working
code, and delete it once it's merged. A visual explanation of branching is given by
`Learn Git Branching <https://learngitbranching.js.org/>`__. Older tutorials use
``git checkout`` both to switch branches and to restore files; ``git switch`` and
``git restore`` (Git 2.23+) replace it for everyday use.

.. _remotes-and-hosting-platforms:

Remotes and hosting platforms
-----------------------------

**[Essential]**

A **remote** is a copy of the repository elsewhere, usually on a hosting platform
(:numref:`fig-remote`). By convention the remote is called ``origin``. Four commands exchange
work with a remote:

- ``git clone <url>`` copies an existing repository;
- ``git push`` sends commits to the remote;
- ``git pull`` fetches commits from the remote and merges them into your current branch;
- ``git fetch`` fetches only.

Authentication
^^^^^^^^^^^^^^

GitHub must know who you are before it accepts a push, so you need a GitHub account, and Git
must be able to sign in to it on your behalf. On Windows we suggest HTTPS
with `Git Credential Manager <https://github.com/git-ecosystem/git-credential-manager>`__
(GCM), which is installed with Git for Windows and signs you in through your web browser on the
first push. On macOS and Linux we suggest an SSH key, because the tools are already installed.
Both routes are set out step by step in :ref:`tutorial-authentication`, and in
`Connecting to GitHub with SSH <https://docs.github.com/en/authentication/connecting-to-github-with-ssh>`__.

Publishing ``coolfit``
^^^^^^^^^^^^^^^^^^^^^^

To publish ``coolfit``, we create an empty repository on the hosting platform, add it as the
remote ``origin`` and push ``main``:

.. code-block:: console

   $ git remote add origin <url-from-hosting-platform>
   $ git push -u origin main

Create the new repository without a README, licence or ``.gitignore``: if the platform adds
files of its own, the remote has commits that your repository doesn't, and the first push is
rejected. The ``-u`` option records ``origin/main`` as the counterpart of your local ``main``,
so that afterwards a plain ``git push`` or ``git pull`` suffices.

.. _fig-remote:

.. figure:: figures/your-computer-and-hosting-platform-prod.svg
   :alt: Your computer and hosting platform.
   :width: 100%
   :align: center

   Your computer and the hosting platform.

A typical day
-------------

**[Essential]**

Once a repository is set up, most days follow the same loop: pull, edit and test, check what
changed, stage, commit and push.

.. code-block:: console

   $ git pull
   $ # ... edit files, run tests ...
   $ git status
   $ git add <files>
   $ git commit
   $ git push

Here ``git commit`` without ``-m`` opens your editor (see :ref:`first-time-setup`), so that you
can write a longer message. Save the file and close the editor to complete the commit.

Part II – Good practice for your own projects
=============================================

.. _setting-up-a-repository-well:

Setting up a repository well
----------------------------

**[Essential]**

We suggest that you start from the ``coolfit`` layout above. The rule of thumb is to track what
you write and to ignore what the computer generates. Track the source, tests, documentation,
``pyproject.toml`` and small example inputs. Don't track results, generated files, large or raw
data, credentials, editor settings or virtual environments
(`The Turing Way: Checklist <https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/>`__):
anything that can be produced again from the tracked files only adds bulk to the history.

Add a ``README.md`` and a ``LICENSE`` from the first commit. The README says what the project
does and how to install and run it, and the licence says what others may do with the code.

If the project is used on more than one operating system, a ``.gitattributes`` file keeps line
endings consistent (`gitattributes docs <https://git-scm.com/docs/gitattributes>`__):

.. code-block:: text

   * text=auto
   *.py  text eol=lf
   *.sh  text eol=lf
   *.bat text eol=crlf
   *.png binary

The first line lets Git recognise text files and store them with LF line endings. The next
three fix the line endings that those kinds of file have in your working tree, whatever the
operating system, and the last tells Git to leave PNG images untouched.

.. admonition:: Advice

   Consider adding ``CHANGELOG.md`` and ``CONTRIBUTING.md``, and recording per-file licence
   metadata with `REUSE <https://reuse.software/>`__.

Making good commits
-------------------

**[Essential]**

We suggest one logical change per commit, and that you commit small and often. A logical change
is one that you can describe in a single line and undo without undoing anything else. In
``coolfit``, the unit correction and the weighted fit are separate commits for this reason:
either can be reverted, or singled out as the cause of a changed result, without touching the
other.

If you've made two changes to one file before committing, you can still separate them
(**[Recommended]**):

.. code-block:: console

   $ git add -p src/coolfit/fit.py

Git shows each changed block in turn and asks whether to stage it. Answer ``y`` or ``n``,
commit what you've staged, and repeat for the rest.

Each commit should run and pass its tests, because this is what makes ``git bisect`` useful:
that command searches the history for the commit that introduced a change, by having you test
one commit after another (see :ref:`recovering-from-mistakes`).

Writing commit messages
-----------------------

**[Essential]**

A commit message starts with a short summary of about 50 characters, written in the imperative
mood ("Add", "Fix"). A blank line follows, then a body that explains *why* the change was made
(`Chris Beams, "How to Write a Git Commit Message" <https://cbea.ms/git-commit/>`__;
`The Turing Way checklist <https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/>`__).
An example for ``coolfit``, for the change that introduced the weighted fit, is:

.. code-block:: text

   Use weighted least squares in cooling fit

   The logarithm in the fit amplifies measurement error near ambient
   temperature, so each point is now weighted by (T - T_env)^2.

   Fitted k changes from 0.005011 to 0.005008 per second on sample.csv.

The first paragraph of the body says why the change was made, and the second says what effect
it had on the results.

There are two common styles of message. We suggest that you choose one and keep to it.

.. list-table:: Message styles: choose one
   :header-rows: 1
   :widths: 30 40 30

   * - Style
     - Example
     - Trade-off
   * - Free-form (Beams rules)
     - ``Fix unit conversion in fit script``
     - Easy; no tooling
   * - `Conventional Commits 1.0.0 <https://www.conventionalcommits.org/en/v1.0.0/>`__
     - ``fix(scripts): correct unit conversion``
     - Enables automatic changelogs; more to learn

For research code, we suggest that the message says when a change alters numerical results.
Where a commit is shared work, a ``Co-authored-by:`` trailer gives shared credit
(**[Recommended]**). A trailer is a line of the form ``Co-authored-by: Name <email>`` at the end
of the message.

.. _notebooks-data-and-large-files:

Notebooks, data and large files
-------------------------------

**[Essential]** (notebooks, data basics) / **[Going further]** (tools)

Jupyter notebooks
^^^^^^^^^^^^^^^^^

A notebook stores its outputs alongside its code. These outputs make diffs noisy and can leak
data. We suggest that you strip outputs on commit with
`nbstripout <https://github.com/kynan/nbstripout>`__ (``python -m pip install nbstripout``, then ``nbstripout --install``). It should be
noted that the filter is set per clone, so each person must run the install. Alternatives are
`Jupytext <https://jupytext.readthedocs.io/>`__, which pairs notebooks with ``.py`` files, and
`nbdime <https://nbdime.readthedocs.io/>`__, which provides a notebook-aware diff and merge. In
``coolfit`` we keep the logic in ``src/``, and the notebook only imports from it.

Data
^^^^

Keep raw data unchanged and backed up, and record the processing steps in code
(`Wilson et al., 2017) <https://doi.org/10.1371/journal.pcbi.1005510>`__). Plain Git handles
large files poorly, so a dedicated tool is needed
(`The Turing Way: Version Control for Data <https://book.the-turing-way.org/reproducible-research/vcs/vcs-data/>`__).
In ``coolfit`` we track ``data/sample.csv`` and describe the location of the full dataset in
``data/README.md``.

.. list-table:: Large-file and data tools
   :header-rows: 1
   :widths: 20 40 40

   * - Tool
     - Model
     - Notes
   * - `Git LFS <https://git-lfs.com/>`__
     - Pointer files + LFS storage
     - Supported by major platforms; storage quotas
   * - `git-annex <https://git-annex.branchable.com/>`__
     - Links + many storage back ends
     - Basis of DataLad
   * - `DataLad <https://www.datalad.org/>`__
     - Datasets as nested repositories
     - Strong provenance
   * - `DVC <https://dvc.org/>`__
     - Pointer files + remote storage + pipelines
     - Common in machine learning

We don't recommend a single tool. The choice depends on the size of the data, where it is
stored and the skills of the team.

Keeping secrets out of Git
--------------------------

**[Essential]**

Never commit passwords, tokens, personal data or restricted data. Keep secrets in ignored local
files or in environment configuration.

**[Recommended]** You can scan for secrets automatically with hooks or continuous integration
(CI), e.g. with `gitleaks <https://github.com/gitleaks/gitleaks>`__.

If a secret is committed:

#. Revoke or rotate it first. This may be enough on its own.
#. To purge a file from the whole history, use git-filter-repo (version 2.47 or later):

   .. code-block:: console

      $ git-filter-repo --sensitive-data-removal --invert-paths --path <file>

   To remove a piece of text and keep the file, use ``--replace-text`` in place of
   ``--invert-paths --path <file>``, as the page linked below describes.
#. Tell collaborators; old copies may survive in clones, forks and cached views.

These steps follow
`GitHub Docs: Removing sensitive data <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository>`__,
which gives the full procedure, including the force-push that follows the purge and the request
to GitHub Support to clear cached copies. Report personal-data incidents through your
organisation's usual route.

Linking code to results
-----------------------

**[Essential]**

A figure or a number in a paper was produced by one particular state of your code, and months
later you may need to know which. However, a results file says nothing by itself about the code
that wrote it. Git already gives every state of the code a name, the commit ID, so we suggest
that you write that name into each result (:numref:`fig-code-to-results`).

The command ``git describe --always --dirty --tags`` prints a short description of the current
state: the nearest tag if there is one, and otherwise the short commit ID. In ``coolfit``, we'll
we can edit ``run_fit.py`` so that this is always written at the top of the results file. Edit 
``scripts/run_fit.py`` and add

.. code-block:: python

   import subprocess
   import sys

   version = subprocess.run(
       ["git", "describe", "--always", "--dirty", "--tags"],
       capture_output=True,
       text=True,
       check=True,
   ).stdout.strip()

to the top of the file, then change the section where we write CSV header

.. code-block:: python

   with open("results/fit.csv", "w") as f:
       f.write(f"# code_version: {version}\n")
       f.write(f"# python: {sys.version.split()[0]}\n")
       f.write(f"k_per_second\n{k}\n")

After committing and running ``python scripts/run_fit.py``, ``results/fit.csv`` now looks like

.. code-block:: text

   # code_version: 058e9b9
   # python: 3.12.16
   k_per_second
   0.005008102651532616

Lines that begin with ``#`` are a common convention for comments in data files, but not every
program that reads a CSV file expects them. This is a good reason to read your results with a
well-maintained, up-to-date library: ``numpy.loadtxt`` skips such lines by default, and
``pandas.read_csv`` does so when given ``comment="#"``.

Three further habits make the record complete:

- **Commit before a run that you intend to keep.** If the code has uncommitted edits, the
  result can't be recreated from the history. The ``--dirty`` option marks such a result by
  adding ``-dirty`` to the description, and ``run_fit.py`` prints a warning when it sees it.
- **Record the environment.** The same code can give different numbers with different package
  versions. List the installed packages in a file (``python -m pip freeze > requirements.txt``,
  or a lock file) and commit it.
- **Tag the state behind a paper.** ``git tag -a v1.0.0 -m "Version used in <paper>"`` gives the
  commit a name that you can quote, and results produced from it then record ``v1.0.0``. Later,
  ``git switch --detach v1.0.0`` returns the working tree to that state.

The input data are the third ingredient of a result. Tracking which data produced which result
is beyond the scope of this guide, but be aware that a commit ID says nothing about it.

.. _fig-code-to-results:

.. figure:: figures/code-to-results-prod.svg
   :alt: From a tagged commit to a figure in a paper.
   :width: 100%
   :align: center

   From a tagged commit to a figure in a paper. The results file records the version of the code and the environment that produced it.

.. _recovering-from-mistakes:

Recovering from mistakes
------------------------

**[Recommended]**

Once work is committed, Git rarely loses it. Three commands cover most of the situations that
:ref:`undoing-things` doesn't:

.. list-table::
   :header-rows: 1
   :widths: 34 22 44

   * - Situation
     - Command
     - What it does
   * - "I lost a commit"
     - ``git reflog``
     - Lists every state that your branches have been in, so that you can find the ID again
   * - Move a branch back (before you push)
     - ``git reset --hard <commit>``
     - Makes the branch point at an earlier commit; discards uncommitted edits
   * - Find the commit that changed a result
     - ``git bisect``
     - Searches the history by having you test one commit after another
       (`docs <https://git-scm.com/docs/git-bisect>`__)

Plain-language recipes for many other situations are collected at
`Oh Shit, Git!?! <https://ohshitgit.com/>`__.

Part III – Working with others and publishing
=============================================

Collaborating through a hosting platform
----------------------------------------

**[Essential]**

Hosting platforms provide two features that organise collaboration. **Issues** are used to discuss
a change before writing it. **Pull requests** are used to propose a change, explain what it
does and why, and get it reviewed
(`The Turing Way checklist <https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/>`__).
:numref:`fig-pull-request` follows a colleague's change to ``model.py`` from a new branch to
the merge into ``main``.

A pull request starts from a branch that you've pushed:

.. code-block:: console

   $ git switch -c fix-ambient
   $ # ... edit, stage and commit ...
   $ git push -u origin fix-ambient

GitHub then offers to open a pull request from the branch
(`GitHub pull requests <https://docs.github.com/en/pull-requests>`__). Describe what the change
does and why, and mention any issue that it settles: writing "Fixes #12" in the description
closes issue 12 when the pull request is merged. Further commits that you push to the branch
are added to the pull request, so you can answer review comments in the same place. Once it's
merged, bring your own copy up to date with ``git switch main`` and ``git pull``, and delete
the branch.

.. _fig-pull-request:

.. figure:: figures/pull-merge-request-prod.svg
   :alt: A change proposed by a colleague through a pull request.
   :width: 100%
   :align: center

   A colleague's change via a pull request.

Shared repository or forks
--------------------------

**[Recommended]**

There are two ways to arrange who pushes where. With a shared repository, group members push
branches to one place. With **forks**, each contributor works in their own copy on GitHub and
proposes changes from there.

A shared repository is the simpler arrangement, but everyone who contributes needs permission
to push to it. Forks need no such permission, at the cost of one more copy to keep up to date.
We suggest a shared repository for a research group, and forks for contributions from people
outside it.

If you work from a fork, add the original repository as a second remote, conventionally called
``upstream``, so that you can bring its new commits into your copy:

.. code-block:: console

   $ git remote add upstream <url-of-the-original-repository>
   $ git pull upstream main

Choosing a branching workflow
-----------------------------

**[Recommended]**

A branching workflow is an agreement on how a group uses branches. We don't recommend one
workflow over the others. Instead, we present four common workflows with their strengths and
costs, followed by questions that may help you to choose. The shape of each workflow is drawn
in :numref:`fig-branching-workflows`.

.. list-table::
   :header-rows: 1
   :widths: 22 28 25 25

   * - Workflow
     - Shape
     - Strengths
     - Costs
   * - Single branch
     - Everyone commits to ``main``
     - Simplest
     - Easy to break shared code
   * - Short-lived feature branches (e.g. "GitHub flow")
     - ``main`` + branches merged by pull request
     - Review before merge; simple
     - Needs a review habit
   * - Trunk-based development
     - Integrate into ``main`` at least daily
     - Few conflicts
     - Needs good automated tests
   * - git-flow
     - ``main`` + ``develop`` + feature/release/hotfix
     - Supports several maintained versions
     - More branches and steps

.. _fig-branching-workflows:

.. figure:: figures/branching-workflows-prod.svg
   :alt: Four branching workflows.
   :width: 100%
   :align: center

   Four branching workflows. Dots are commits and ringed dots are merge commits.

Trunk-based development keeps branches to a couple of days
at most
(`trunkbaseddevelopment.com <https://trunkbaseddevelopment.com/short-lived-feature-branches/>`__).
DORA links better delivery to three or fewer active branches and daily merging
(`DORA: Trunk-based development <https://dora.dev/capabilities/trunk-based-development/>`__).
On the other hand, the author of git-flow added a note in 2020 that suggests a simpler workflow
for continuously delivered software, and that git-flow suits software with several versions in
use
(`Driessen, "A successful Git branching model" <https://nvie.com/posts/a-successful-git-branching-model/>`__).

The following questions may help you to choose:

- How many people commit?
- Are there automated tests?
- Do you support old versions (e.g. one cited in a paper)?
- Who reviews changes?

Bringing work together: merge, rebase, squash
---------------------------------------------

**[Recommended]**

There are three strategies for integrating a branch into ``main``. They produce the same files
but a different history (:numref:`fig-merge-rebase-squash`).

.. list-table::
   :header-rows: 1
   :widths: 28 32 40

   * - Strategy
     - Effect on history
     - Trade-off
   * - Merge commit
     - Keeps the branch shape
     - Full record; busier history
   * - Rebase, then fast-forward
     - Straight line
     - Clean history; rewrites commits
   * - Squash merge
     - One commit per pull request
     - Tidy; loses step-by-step detail

.. warning::

   Don't rewrite history that others have already pulled. A rebase replaces commits with new
   ones, so pushing the result means overwriting the branch on the remote, which is called a
   force-push. If you must force-push your own branch, use ``git push --force-with-lease``,
   which refuses to overwrite commits on the remote that you haven't yet fetched.

.. _fig-merge-rebase-squash:

.. figure:: figures/merge-rebase-squash-prod.svg
   :alt: The same work integrated by merge, rebase and squash.
   :width: 100%
   :align: center

   The same work integrated by merge, rebase and squash.

Resolving conflicts
-------------------

**[Essential]**

A **conflict** means that two changes touched the same lines, so Git can't combine them for
you. It's normal, and nothing is lost. In ``coolfit``, a conflict arises when two people change
the default ambient temperature in ``model.py``: you set it to 21 °C on ``main``, and a
colleague sets it to 22 °C on the branch ``fix-ambient``. When the branch is merged, Git stops
and tells you where the problem is:

.. code-block:: console

   $ git merge fix-ambient
   Auto-merging src/coolfit/model.py
   CONFLICT (content): Merge conflict in src/coolfit/model.py
   Automatic merge failed; fix conflicts and then commit the result.

Git has written both versions into the file, between three lines of markers. The lines
between ``<<<<<<<`` and ``=======`` are yours (``HEAD``), and the lines between ``=======`` and
``>>>>>>>`` come from the branch that you're merging:

.. code-block:: text

   <<<<<<< HEAD
   def temperature(t, k, t0, t_env=21.0):
   =======
   def temperature(t, k, t0, t_env=22.0):
   >>>>>>> fix-ambient

To resolve the conflict:

#. Read both sides and decide what the code should be: one side, the other, or a combination
   (`The Turing Way checklist <https://book.the-turing-way.org/reproducible-research/vcs/vcs-checklist/>`__).
#. Edit the file so that it contains the lines you want, and delete the three marker lines.
#. Stage the file, which tells Git that the conflict is resolved, and commit to complete the
   merge:

   .. code-block:: console

      $ git add src/coolfit/model.py
      $ git commit

At any point before the commit, ``git status`` lists the files that are still in conflict, and
``git merge --abort`` abandons the merge and puts everything back as it was before you started.

Git 2.56 adds ``git add --resolved``, which stages resolved files only and stops if conflict
markers remain
(`Git 2.56.0 release notes <https://code.googlesource.com/git/+/master/Documentation/RelNotes/2.56.0.adoc>`__).

Reviewing code
--------------

**[Recommended]**

A review is a second reading of a change before it's merged. It catches mistakes, and it means
that at least two people understand each part of the code. On GitHub, the reviewer reads the
changes in the pull request, comments on particular lines, and then approves it or asks for
changes
(`GitHub: About pull request reviews <https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews>`__).

We suggest that you keep pull requests small, since a small change gets a careful reading and
a large one tends not to. Review the science, not just the style. A reviewer might ask:

- Does the change do what its description says?
- Are units, tolerances and edge cases handled correctly?
- Is there a test for it, and do the tests pass?
- Does it alter numerical results, and if so, does the commit message say so?
- Could you follow the code without the author explaining it?

Automating checks
-----------------

**[Recommended]** / **[Going further]**

Checks that run automatically catch problems before a reviewer has to, and
:numref:`fig-commit-to-merge-checks` shows where each one sits between a commit and a merge.

Local hooks run on your own computer before each commit. They're managed with
`pre-commit <https://pre-commit.com/>`__, which reads a file called
``.pre-commit-config.yaml``:

.. code-block:: yaml

   repos:
     - repo: https://github.com/pre-commit/pre-commit-hooks
       rev: v5.0.0
       hooks:
         - id: check-added-large-files
         - id: end-of-file-fixer
     - repo: https://github.com/kynan/nbstripout
       rev: 0.8.1
       hooks:
         - id: nbstripout

Install it with ``python -m pip install pre-commit``, then run ``pre-commit install`` once in
the repository. ``pre-commit autoupdate`` moves each ``rev`` to the newest version.

Continuous integration (CI) runs checks on GitHub's computers for every push and pull request.
With GitHub Actions, a file such as ``.github/workflows/tests.yml`` runs the tests on three
operating systems:

.. code-block:: yaml

   name: tests
   on: [push, pull_request]
   jobs:
     test:
       strategy:
         matrix:
           os: [ubuntu-latest, windows-latest, macos-latest]
       runs-on: ${{ matrix.os }}
       steps:
         - uses: actions/checkout@v4
         - uses: actions/setup-python@v5
           with:
             python-version: "3.12"
         - run: python -m pip install -e . pytest
         - run: python -m pytest

Finally, a protected ``main`` branch can require a review and passing checks before a merge
(`GitHub: protected branches <https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches>`__).

.. _fig-commit-to-merge-checks:

.. figure:: figures/commit-to-merge-checks-prod.svg
   :alt: From commit to merge with automated checks.
   :width: 100%
   :align: center

   From commit to merge with automated checks.

Releases and versions
---------------------

**[Recommended]**

A **release** is a tagged commit that you publish as a version of the software. To make one,
create the tag as described in "Linking code to results" and send it to GitHub:

.. code-block:: console

   $ git push origin v1.0.0

The tag has to be named, because a plain ``git push`` doesn't send tags. On GitHub you can then
draft a release from the tag: give it a title and a short account of what changed, and GitHub
attaches an archive of the source at that commit
(`GitHub: About releases <https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases>`__).

For version numbers, two common schemes are
`Semantic Versioning <https://semver.org/>`__, in which the three numbers signal breaking
changes, new features and fixes, and `Calendar Versioning <https://calver.org/>`__, which uses
the date. For research code, we suggest at least one release for each paper. For recording what
changed between releases, we suggest the format described by
`Keep a Changelog <https://keepachangelog.com/en/2.0.0/>`__ (version 2.0.0, which doesn't
require Semantic Versioning).

Making software citable
-----------------------

**[Recommended]**

The FAIR principles for research software ask for persistent identifiers, metadata and clear
licences (`FAIR4RS Principles v1.0 <https://doi.org/10.15497/RDA00068>`__;
`Barker et al., 2022 <https://doi.org/10.1038/s41597-022-01710-x>`__), and a project under
version control is the starting point for each of these.

A ``CITATION.cff`` file in the repository root holds citation metadata in plain text
(`Citation File Format <https://github.com/citation-file-format/citation-file-format>`__).
GitHub shows a "Cite this repository" link from it
(`GitHub Docs: About CITATION files <https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files>`__).
Zenodo can archive releases and mint DOIs; it has a GitHub integration and also accepts manual
software uploads
(`Zenodo Help: GitHub and Software <https://help.zenodo.org/docs/github/>`__). It should be
noted that if ``.zenodo.json`` exists, Zenodo ignores the ``CITATION.cff`` metadata
(`Zenodo Help: CITATION.cff <https://help.zenodo.org/docs/github/describe-software/citation-file/>`__).
In addition, `Software Heritage <https://www.softwareheritage.org/>`__ archives public
repositories from any platform. :numref:`fig-tag-to-doi` summarises the route from a tag to a
DOI that can be cited.

.. _fig-tag-to-doi:

.. figure:: figures/tag-to-doi-prod.svg
   :alt: From a tag to a citable DOI.
   :width: 100%
   :align: center

   From tag to citable DOI.

Handover and ownership
----------------------

**[Recommended]**

Research software usually outlives the stay of the person who wrote it. A few arrangements make
a handover routine:

- Keep repositories in a GitHub organisation that belongs to the group, not in a personal
  account, so that access doesn't depend on one person
  (`GitHub: About organizations <https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/about-organizations>`__).
  A repository that began in a personal account can be transferred.
- Give at least two people the right to administer each repository.
- Before someone leaves, check that their work is pushed, even if it's an unfinished branch.
- Keep the README current, so that a newcomer can install and run the code without asking.

.. _looking-ahead-git-3:

Looking ahead: Git 3.0
======================

**[Going further]**

Git 3.0 plans the following changes, which affect **new** repositories and builds. Existing repositories
keep working.

- SHA-256 object IDs.
- ``reftable`` reference storage.
- ``main`` as the initial branch.
- Rust required to build Git.
- ``safe.bareRepository = explicit``.

The schedule discussed at the contributor summit is 2.98 in December 2026, then 2.99 and 3.0
together in spring 2027 (the version numbers jump from 2.56 to 2.98 deliberately)
(`GitLab: What's new in Git 2.56.0 <https://about.gitlab.com/blog/whats-new-in-git-2-56-0/>`__).
However, Git's own document says that there's no fixed date yet
(`Git BreakingChanges <https://github.com/git/git/blob/master/Documentation/BreakingChanges.adoc>`__).

If you followed this guide, ``init.defaultBranch`` is already set (see
:ref:`first-time-setup`). We suggest that you check platform support before creating SHA-256
repositories.

Out of scope: HPC and shared file systems
=========================================

Git on high-performance computing (HPC) clusters and shared file systems will be covered in a
separate guide.

Appendices
==========

Quick reference
---------------

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Task
     - Command
   * - See what changed
     - ``git status``, ``git diff``
   * - Stage
     - ``git add <file>``
   * - Commit
     - ``git commit``
   * - History
     - ``git log --oneline --graph``
   * - New branch
     - ``git switch -c <name>``
   * - Push / pull / fetch
     - ``git push`` / ``git pull`` / ``git fetch``

Repository checklist
--------------------

- README: what, why, how to run
- LICENSE
- ``.gitignore`` and ``.gitattributes``
- CITATION.cff
- No secrets or large data committed
- Notebook outputs stripped
- Tests run automatically
- Results record the commit ID
- Releases tagged and archived

.. _glossary:

Glossary
--------

Branch
   A named line of work.

CI (continuous integration)
   A service that runs checks, such as tests, automatically each time changes are pushed.

Clone
   To copy an existing repository; also the copy itself.

Commit
   A saved snapshot of the whole project, with a message.

Commit ID (hash)
   The long hexadecimal name of a commit. A short prefix usually suffices.

Conflict
   The result of two changes that touched the same lines, which Git can't combine for you.

DOI
   Digital object identifier: a persistent identifier for a published object, such as a paper,
   a dataset or a software release.

Fast-forward
   A merge in which Git only moves a branch forward to the end of another, because the first
   has no new commits of its own. No merge commit is made.

Fetch
   To get commits from a remote without merging them.

Fork
   Your own copy of a repository on a hosting platform.

Git GUI
   A graphical program that runs Git commands for you.

HEAD
   Git's name for the commit that you're currently on.

History
   The committed snapshots of a project, each pointing back to the one before.

Hosting platform
   A website that stores a copy of a repository and adds collaboration features. This guide
   uses GitHub; GitLab, Bitbucket and Codeberg are others.

Issue
   A discussion on a hosting platform about a bug or a proposed change.

Merge
   To combine the work of one branch into another.

Merge commit
   A commit with two parents, which records that two lines of work were combined.

Origin
   The conventional name of a remote.

Pull
   To fetch commits from a remote and merge them into your current branch.

Pull request
   A proposed change on a hosting platform, which others can review before it's merged. Some
   platforms call it a merge request.

Push
   To send commits to a remote.

Rebase
   To replay the commits of a branch on top of another commit, which creates new commits with
   the same changes.

Release
   A tagged commit that is published as a version of the software.

Remote
   A copy of the repository elsewhere, usually on a hosting platform.

Repository
   A project folder plus its history.

Stage
   To put the changes to a file into the staging area, with ``git add``.

Staging area (index)
   The changes chosen for the next commit.

Tag
   A permanent name for one commit, used to mark a release or the version behind a paper.

Untracked
   Said of a file that is present in the folder but not yet recorded by Git.

Working tree
   The files you edit.

Further reading
---------------

- `Software Carpentry: Version Control with Git <https://swcarpentry.github.io/git-novice/>`__
- `Pro Git (Chacon & Straub) <https://git-scm.com/book/en/v2>`__
- `Learn Git Branching <https://learngitbranching.js.org/>`__
- `The Turing Way: Version Control <https://book.the-turing-way.org/reproducible-research/vcs/>`__
- `Scientific Python Development Guide <https://learn.scientific-python.org/development/>`__
- `Wilson et al. 2017, "Good enough practices in scientific computing" <https://doi.org/10.1371/journal.pcbi.1005510>`__
- `Wilson et al. 2014, "Best Practices for Scientific Computing" <https://doi.org/10.1371/journal.pbio.1001745>`__
- `FAIR4RS Principles <https://doi.org/10.15497/RDA00068>`__
- `Better Scientific Software (BSSw) <https://bssw.io/>`__
- `Society of Research Software Engineering <https://society-rse.org/>`__
- `Git documentation <https://git-scm.com/docs>`__
