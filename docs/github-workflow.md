# Git and GitHub workflow

Run commands in the **data-ai-learning-path** repository terminal in VS Code.

## First publication

The local repository has been initialized on `main`. If using a copied folder without .git, first run `git init -b main`.

1. Create an empty GitHub repository named `data-ai-learning-path`. Choose Public for a portfolio. Do not initialise it with a README, license or .gitignore.
2. Check your Git identity with `git var GIT_AUTHOR_IDENT`. If missing, set your real chosen name and GitHub verified email (or GitHub-provided noreply address) using repository-local `git config user.name "YOUR NAME"` and `git config user.email "YOUR EMAIL"`.
3. Review and commit the prepared materials:

```powershell
git status
git add .
git diff --cached --stat
git diff --cached
git commit -m "chore: scaffold data and AI learning path"
```

4. Replace YOUR_USERNAME below with your actual GitHub account:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/data-ai-learning-path.git
git remote -v
git push -u origin main
```

Authenticate through your configured Git credential manager/browser when prompted. Never embed a token in the URL or commit it. If origin already exists, inspect `git remote -v` before changing anything. If the remote has existing commits, reconcile its history before pushing; do not force-push.

## After a learning session

Save files from Workbench or download the Colab notebook into the correct session folder. Update notes and PROGRESS.md based on what actually ran.

```powershell
git status
git diff
git add 01-sql/day-01 PROGRESS.md
git diff --cached
git commit -m "day-01: complete SQL fundamentals and record checks"
git push
```

For unfinished work, use a message such as `day-01: attempt exercises 01 to 04` and keep status In progress. Substitute the relevant paths for later sessions.

Before each commit, inspect notebook outputs as well as source. Ignore rules do not remove already tracked files. Publish only shareable data and genuine results.

For the initial import procedure, see [GitHub's official guide](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).
