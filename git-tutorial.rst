*********************************************
A first hour with Git: the coolfit tutorial
*********************************************

This tutorial accompanies :doc:`git-best-practices`. It's for readers who have never used Git.
In about an hour you'll turn a small Python project, ``coolfit``, into a Git repository, make
several commits, try an idea on a branch and publish the result on a hosting platform. Part I
of the guide summarises the same concepts and explains them more fully; we suggest that you
read it afterwards. The figures that this tutorial refers to are in the guide.

A fuller introduction, which takes about half a day, is
`Software Carpentry: Version Control with Git <https://swcarpentry.github.io/git-novice/>`__.

.. contents:: Contents
   :local:
   :depth: 2

Before you start
----------------

You need Git installed and configured. Carry out the two steps in :ref:`setting-up-git` of the
guide (Installing Git and First-time setup), then return here.

You also need a text editor for code, such as VS Code, since the tutorial asks you to change
two files and create one. Notepad and TextEdit aren't suitable: they can add a ``.txt``
extension or rich-text formatting without telling you.

The ``coolfit`` example also needs Python 3, which you can get from
`python.org/downloads <https://www.python.org/downloads/>`__. On Windows this installs the
Python install manager, which is the route that the Python documentation recommends
(`Using Python on Windows <https://docs.python.org/3/using/windows.html>`__). On Linux, Python
is usually installed already, although Debian and Ubuntu need the ``python3-venv`` package for
the virtual environment that we create later. If you already use a conda distribution, its
Python works as well. Check that Python is available:

.. code-block:: console

   $ python --version

On macOS and Linux the command may be ``python3``. If so, use ``python3`` wherever this tutorial
writes ``python`` outside a virtual environment.

.. admonition:: On Windows

   If you see "Python was not found; run without arguments to install from the Microsoft
   Store", Python isn't installed. Install it from python.org as described above, then open a
   new Git Bash window and try again.

Starting the ``coolfit`` repository
-----------------------------------

To follow the example you need the ``coolfit`` starting files on your computer. Download
:download:`coolfit.zip <downloads/coolfit.zip>` and unzip it, which gives a folder called
``coolfit``. At this point ``coolfit`` is an ordinary folder and not yet a Git repository. The
starting files are a subset of the layout in :numref:`fig-coolfit-structure` of the guide:
files such as ``.gitignore`` are created at the point where they're introduced.

.. admonition:: On Windows

   "Extract All" may create a ``coolfit`` folder inside another ``coolfit`` folder. Use the
   inner one, which contains ``README.md``.

   We suggest that you keep repositories on a local drive: Git can misbehave on network (Samba)
   shares and leave ``.git/index.lock`` behind.

   .. todo::

      Source for the network-share advice. It was previously cited from the Git Cola manual.

.. todo::

   Update this download once the document is finished: rebuild ``coolfit.zip`` from the final
   starting files (see ``README.md``), upload it to Zenodo and replace the link above with the
   DOI of that version. Before uploading, replace the ``<location>`` placeholder in
   ``data/README.md``.

Throughout this tutorial, type each command as it's shown and compare what Git prints with the
output given here. Commit IDs (such as ``aaed4bd`` below) are computed from the content, author
and date of a commit, so yours will differ from ours. Older versions of Git also word some
messages differently.

Open a terminal in the folder that contains ``coolfit``, or open one anywhere and use ``cd`` to
get there. Then move into the project folder, turn it into a repository and ask Git what it
sees:

.. code-block:: console

   $ cd coolfit
   $ git init
   Initialized empty Git repository in <path>/coolfit/.git/
   $ git status
   On branch main

   No commits yet

   Untracked files:
     (use "git add <file>..." to include in what will be committed)
           LICENSE
           README.md
           data/
           notebooks/
           pyproject.toml
           scripts/
           src/
           tests/

   nothing added to commit but untracked files present (use "git add" to track)

The ``git init`` command creates a hidden folder called ``.git``, in which Git keeps everything
that it records. ``git status`` then reports every file as untracked: Git can see the files, but
it isn't yet recording them. The first line, ``On branch main``, names the line of work that
you're on; branches are explained later in this tutorial.

Before going further, you need three terms. Git keeps your work in three areas
(:numref:`fig-three-areas` of the guide):

- the working tree, which holds the files you edit;
- the staging area, which holds the changes you've chosen for the next commit;
- the history, which holds the commits.

A commit is a saved snapshot of the whole project, with a message that describes it. To stage a
file is to put its changes into the staging area, which is what ``git add`` does. Recording a
change therefore takes two steps: you stage it, then you commit it. Stage all of the files now
and check again:

.. code-block:: console

   $ git add .
   $ git status
   On branch main

   No commits yet

   Changes to be committed:
     (use "git rm --cached <file>..." to unstage)
           new file:   LICENSE
           new file:   README.md
           new file:   data/README.md
           new file:   data/sample.csv
           new file:   notebooks/explore.ipynb
           new file:   pyproject.toml
           new file:   scripts/run_fit.py
           new file:   src/coolfit/__init__.py
           new file:   src/coolfit/fit.py
           new file:   src/coolfit/model.py
           new file:   tests/test_model.py

.. admonition:: On Windows

   ``git add`` and ``git diff`` may print warnings such as ``warning: in the working copy of
   'README.md', LF will be replaced by CRLF the next time Git touches it``. They're harmless.
   They refer to the line endings described in :ref:`first-time-setup`.

The command ``git add .`` stages every file in the current folder. The files are now in the
staging area, but they aren't yet part of the history. Commit them with a message, then list
the history to confirm that the commit was recorded (we've shortened the list of files in
the output to ``...``):

.. code-block:: console

   $ git commit -m "Add cooling model, fit and tests"
   [main (root-commit) aaed4bd] Add cooling model, fit and tests
    11 files changed, 99 insertions(+)
    create mode 100644 LICENSE
    ...
   $ git log --oneline
   aaed4bd Add cooling model, fit and tests

For more detail, see
`Pro Git: Getting a Git Repository <https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository>`__
and
`Software Carpentry: Tracking Changes <https://swcarpentry.github.io/git-novice/04-changes.html>`__.

Looking at changes and history
------------------------------

The commands that show the state of a repository are listed in :ref:`looking-at-changes` of
the guide. The fit script contains a mistake that we can use to see them at work. The times in
``data/sample.csv`` are in minutes, but the script passes them to the fit unchanged, so the
cooling constant that it reports as "per second" is in fact per minute. Open
``scripts/run_fit.py`` in your editor and change the line

.. code-block:: python

   times = [t for t, _ in rows]

to

.. code-block:: python

   times = [60 * t for t, _ in rows]  # minutes to seconds

Save the file, then ask Git what has changed:

.. code-block:: console

   $ git status
   On branch main
   Changes not staged for commit:
     (use "git add <file>..." to update what will be committed)
     (use "git restore <file>..." to discard changes in working directory)
           modified:   scripts/run_fit.py

   no changes added to commit (use "git add" and/or "git commit -a")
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

In the output of ``git diff``, the line that begins with ``-`` was removed and the line that
begins with ``+`` was added. The other lines are unchanged and are shown for context. Stage the
change, commit it and look at the history:

.. code-block:: console

   $ git add scripts/run_fit.py
   $ git commit -m "Fix unit conversion in fit script"
   [main ee99785] Fix unit conversion in fit script
    1 file changed, 1 insertion(+), 1 deletion(-)
   $ git log --oneline
   ee99785 Fix unit conversion in fit script
   aaed4bd Add cooling model, fit and tests

The history lists the newest commit first. Commit IDs are long hexadecimal names, and a short
prefix usually suffices to identify a commit: ``git show ee99785`` (with your own ID) prints
the author, date, message and changes of the second commit.

Ignoring files
--------------

So far every file in the folder belongs in the repository. This changes as soon as we run the
code. For this you need Python 3 (see "Before you start"). Create a virtual environment,
install ``coolfit`` into it and run the fit:

.. code-block:: console

   $ python -m venv .venv
   $ source .venv/bin/activate
   $ python -m pip install -e .
   $ python scripts/run_fit.py
   k = 0.005011 per second

.. admonition:: On Windows

   The second command differs. In Git Bash, activate the environment with
   ``source .venv/Scripts/activate``.

The third command needs an internet connection, and ``pip`` prints several lines of progress
that we've omitted. The virtual environment stays active until you close the terminal. If you open a new terminal
later, activate it again with the second command before you run the script.

Now ask Git what it sees:

.. code-block:: console

   $ git status
   On branch main
   Untracked files:
     (use "git add <file>..." to include in what will be committed)
           .venv/
           results/
           src/coolfit.egg-info/
           src/coolfit/__pycache__/

   nothing added to commit but untracked files present (use "git add" to track)

None of these belongs in the history. The virtual environment and the ``.egg-info`` folder are
created by the installation, ``__pycache__/`` is written by Python when it imports ``coolfit``,
and ``results/`` is written by the script, so all four can be generated again from the files
that are tracked. With Python 3.13 or later, ``.venv/`` is missing from this list, because the
virtual environment ignores itself.

A file named ``.gitignore`` lists the files that Git shouldn't track
(`gitignore docs <https://git-scm.com/docs/gitignore>`__). Create a file called ``.gitignore``
in the ``coolfit`` folder with the following content. Create it in your code editor and not in
Notepad, which may save it as ``.gitignore.txt``; you can confirm the name with ``ls -a``.

.. code-block:: text

   results/
   data/*
   !data/README.md
   !data/sample.csv
   __pycache__/
   *.egg-info/
   .venv/
   .ipynb_checkpoints/

Each line is explained in :ref:`ignoring-files` of the guide.

With the ``.gitignore`` in place, the generated files disappear from ``git status`` and only
the new file remains. The ``.gitignore`` is itself part of the project, so we commit it:

.. code-block:: console

   $ git status
   On branch main
   Untracked files:
     (use "git add <file>..." to include in what will be committed)
           .gitignore

   nothing added to commit but untracked files present (use "git add" to track)
   $ git add .gitignore
   $ git commit -m "Ignore results, caches and the virtual environment"
   [main 02a1eb4] Ignore results, caches and the virtual environment
    1 file changed, 8 insertions(+)
    create mode 100644 .gitignore

Undoing things: the basics
--------------------------

The commands that undo everyday mistakes are tabulated in :ref:`undoing-things` of the guide.
To try the first of them, open ``README.md``, add a line of text at the end and save the file.
Git reports the change, and ``git restore`` removes it:

.. code-block:: console

   $ git status
   On branch main
   Changes not staged for commit:
     (use "git add <file>..." to update what will be committed)
     (use "git restore <file>..." to discard changes in working directory)
           modified:   README.md

   no changes added to commit (use "git add" and/or "git commit -a")
   $ git restore README.md
   $ git status
   On branch main
   nothing to commit, working tree clean

.. warning::

   ``git restore <file>`` permanently discards the uncommitted edits to that file. Git can't
   recover them.

Branches
--------

A branch is a named line of work. In ``coolfit`` we use a branch to try a weighted
least-squares fit, so that ``main`` keeps working whilst we experiment. First create the branch
and switch to it:

.. code-block:: console

   $ git switch -c try-weighted-fit
   Switched to a new branch 'try-weighted-fit'

Now open ``src/coolfit/fit.py`` and replace the last line of ``fit_k`` (the line that begins
with ``return``) with the following four lines:

.. code-block:: python

       w = [(temp - t_env) ** 2 for temp in temps]
       return -sum(wi * t * yi for wi, t, yi in zip(w, times, y)) / sum(
           wi * t * t for wi, t in zip(w, times)
       )

The weights reduce the influence of measurements close to the ambient temperature, where the
logarithm in the fit amplifies measurement error. Run the fit again to see the effect (the
virtual environment must still be active), then commit the change. The commit is recorded on
the branch, not on ``main``:

.. code-block:: console

   $ python scripts/run_fit.py
   k = 0.005008 per second
   $ git add src/coolfit/fit.py
   $ git commit -m "Use weighted least squares in cooling fit"
   [try-weighted-fit 73c9fa1] Use weighted least squares in cooling fit
    1 file changed, 4 insertions(+), 1 deletion(-)

We're satisfied with the weighted fit, so we switch back to ``main`` and merge the branch. If
you open ``fit.py`` after the first command below, you'll find the unweighted version: the
change exists only on the branch until it's merged. When you run ``git merge``, Git opens
your editor with a suggested message ("Merge branch 'try-weighted-fit'"). Save the file and
close the editor to complete the merge.

.. code-block:: console

   $ git switch main
   Switched to branch 'main'
   $ git merge --no-ff try-weighted-fit
   Merge made by the 'ort' strategy.
    src/coolfit/fit.py | 5 ++++-
    1 file changed, 4 insertions(+), 1 deletion(-)
   $ git log --oneline --graph
   *   040ab27 Merge branch 'try-weighted-fit'
   |\
   | * 73c9fa1 Use weighted least squares in cooling fit
   |/
   * 02a1eb4 Ignore results, caches and the virtual environment
   * ee99785 Fix unit conversion in fit script
   * aaed4bd Add cooling model, fit and tests

The ``--graph`` option draws the branches beside the list of commits, and the history now has
the shape shown in :numref:`fig-branch-and-merge` of the guide. We pass
``--no-ff`` so that Git records a merge commit; :ref:`branches` in the guide explains why. Once
a branch is merged you can delete it with ``git branch -d try-weighted-fit``.

Remotes and hosting platforms
-----------------------------

A remote is a copy of the repository elsewhere, usually on a hosting platform
(:numref:`fig-remote` of the guide). By convention the remote is called ``origin``. The
commands that exchange work with a remote are listed in :ref:`remotes-and-hosting-platforms`
of the guide; in this section we use ``git push``, which sends commits to the remote.

.. _tutorial-authentication:

Authentication
^^^^^^^^^^^^^^

This tutorial uses GitHub as the hosting platform; others work in much the same way. GitHub
must know who you are before it accepts a push, so you need a GitHub account. Create one now at
`github.com <https://github.com/>`__ if you don't have one.

Git must then be able to sign in to that account on your behalf. On Windows we suggest HTTPS
with `Git Credential Manager <https://github.com/git-ecosystem/git-credential-manager>`__
(GCM), which is installed with Git for Windows.
GCM is a credential helper, that is, a program that signs you in and stores the result
securely, so that Git doesn't ask for it on every push. We suggest it because you sign in
through your web browser, as you would on the GitHub website, and there are no keys or
tokens to create by hand. On macOS and Linux we suggest an SSH key, which is described in the
box below.

On Windows, check that GCM is installed:

.. code-block:: console

   $ git credential-manager --version

If this prints a version number, nothing more is needed. Git for Windows includes GCM and
selects it by default during installation.

.. admonition:: On macOS and Linux

   GCM runs on macOS and Linux, but it has to be installed separately, and on Linux it needs
   additional configuration (see the
   `GCM install instructions <https://github.com/git-ecosystem/git-credential-manager/blob/main/docs/install.md>`__).
   An SSH key is simpler, because the tools are already installed. An SSH key is a pair of
   files: a private key, which stays on your computer, and a public key, which you give to the
   hosting platform so that it can recognise you.

   #. Create the key pair. Press Enter to accept the suggested location, then choose a
      passphrase:

      .. code-block:: console

         $ ssh-keygen -t ed25519 -C "<you@example.org>"

   #. Print the public key and copy the whole line:

      .. code-block:: console

         $ cat ~/.ssh/id_ed25519.pub

   #. Paste it into the SSH keys page of your account settings on GitHub (see
      `Connecting to GitHub with SSH <https://docs.github.com/en/authentication/connecting-to-github-with-ssh>`__).
   #. Test the connection. The first time, SSH asks you to confirm GitHub's fingerprint; type
      ``yes``. GitHub then greets you by your user name:

      .. code-block:: console

         $ ssh -T git@github.com

   Never share or commit the private key (``~/.ssh/id_ed25519``, without ``.pub``). The
   platform guides linked in step 3 also explain how an SSH agent can remember the passphrase,
   so that you aren't asked for it on every push.

Publishing ``coolfit``
^^^^^^^^^^^^^^^^^^^^^^

To publish ``coolfit``, we create an empty repository on GitHub, add it as the remote
``origin`` and push ``main``:

#. On GitHub, create a new repository called ``coolfit``. Create it without a README, licence
   or ``.gitignore``: if GitHub adds files of its own, the remote has commits that your
   repository doesn't, and the first push is rejected. The repository can be public or
   private; choose private if you're unsure, since you can change it later.
#. Copy the address of the new repository, which GitHub shows on the repository's page. If you
   use GCM, copy the HTTPS address, which has the form
   ``https://github.com/<your-username>/coolfit.git``. If you use an SSH key, copy the SSH
   address, which has the form ``git@github.com:<your-username>/coolfit.git``.
#. In the ``coolfit`` folder on your computer, add the remote and push, using that address in
   place of ``<url-from-hosting-platform>``:

   .. code-block:: console

      $ git remote add origin <url-from-hosting-platform>
      $ git push -u origin main

The first time you push, GCM opens a window in your web browser and asks you to sign in to the
platform. Once you've done so, the push continues. With an SSH key there's no sign-in, but
you're asked for the passphrase of the key. Git prints several lines of progress, which end
with:

.. code-block:: text

    * [new branch]      main -> main
   branch 'main' set up to track 'origin/main'.

The ``-u`` option records ``origin/main`` as the counterpart of your local ``main``, so that
from now on a plain ``git push`` or ``git pull`` suffices. If you reload the repository's page
on the hosting platform, you'll see the ``coolfit`` files and all five commits.

Where next
----------

You now have a repository with five commits, a merged branch and a copy on a hosting platform.
Part I of :doc:`git-best-practices` summarises what you've just done, and ends with the loop
of commands that makes up a typical day. Parts II and III then build on this repository.
