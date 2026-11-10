Set up this project folder as a private GitHub repo, using the files in the github-kit folder. Work only inside this folder. Before each command, explain what it does in a few plain words.

1. Check what's ready. Run git --version, gh --version, and gh auth status. If git or gh is missing, stop and tell me to do Step 3 of the GitHub Setup Guide. If I'm not logged in, stop and tell me to do Step 4. Then run git config --global user.email. If it doesn't end in users.noreply.github.com, stop and tell me to do Step 5.

2. Run pwd. If this is my home folder or the dtx-495-ai folder itself, stop. This has to be a project folder. If this folder is already a Git repo, run git rev-parse --show-toplevel. If that prints a different folder than this one, stop and tell me this folder is inside another repo.

3. Find out what I already have. Run git remote -v.
- Not a Git repo yet, or a repo with no remote: follow the New repo steps below.
- A repo with a GitHub remote named origin: follow the Existing repo steps below. Run gh repo view --json visibility,defaultBranchRef. If the repo is public, stop and ask me whether to make it private. From here on, use its default branch wherever this prompt says main.

4. Copy the kit files into place with shell commands. Copy them exactly. Don't retype them.
- github-kit/gitignore to .gitignore
- github-kit/github/workflows/checks.yml to .github/workflows/checks.yml
- github-kit/github/pull_request_template.md to .github/pull_request_template.md
- github-kit/markdownlint-cli2.jsonc to .markdownlint-cli2.jsonc
- github-kit/scripts/check-agent-files.sh to scripts/check-agent-files.sh
- github-kit/opencode/agents/git-helper.md to .opencode/agents/git-helper.md
- github-kit/opencode/commands/save.md and github-kit/opencode/commands/ship.md to .opencode/commands/
- github-kit/GITHUB.md to GITHUB.md
Two exceptions. If .gitignore already exists, don't replace it. Add only the kit's lines it's missing to the end. If any other file already exists where a kit file goes, stop and ask me before replacing it.
Then delete the github-kit folder.

5. Run git status. List every file Git will save. Point out anything that looks like a key, a password, or notes with real names, and wait for me to say it's OK.

6. New repo: if this folder isn't a Git repo yet, run git init -b main. Make the first commit on main: git add . then git commit -m "Set up project". Then create a private repo named after this folder and push it: gh repo create with the folder name, --private, --source=., and --push
Existing repo: make a new branch with git switch -c add-github-kit. Commit the kit files with git commit -m "Add GitHub kit", push the branch, and open a pull request with gh pr create.

7. Turn on these free settings:
- gh repo edit --delete-branch-on-merge --enable-squash-merge --enable-merge-commit=false --enable-rebase-merge=false
- gh api --method PUT "repos/{owner}/{repo}/vulnerability-alerts"
- gh api --method PUT "repos/{owner}/{repo}/automated-security-fixes"

8. Share it with my instructor: gh api --method PUT "repos/{owner}/{repo}/collaborators/productengineered"

9. Try to protect main, so changes only get in through a pull request with passing checks:
gh api --method PUT "repos/{owner}/{repo}/branches/main/protection" -F "required_status_checks[strict]=true" -f "required_status_checks[contexts][]=No secrets" -f "required_status_checks[contexts][]=Agent files" -F "enforce_admins=true" -F "required_pull_request_reviews[required_approving_review_count]=0" -F "restrictions=null"
This only works on GitHub Pro, which comes free with the GitHub Student Developer Pack. If GitHub says it needs an upgrade, skip it and tell me. That's fine.

10. New repo only: create README.md with two lines about my system, taken from AGENTS.md. Don't commit it.

11. Tell me what you set up, what you skipped, and show my repo link with gh repo view --json url.
