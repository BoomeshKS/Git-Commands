# Git-Commands

### 1. Setup & Configuration
| Command | Explanation | Example & Outcome |
|---------|-------------|-------------------|
| `git config --global user.name "Your Name"` | Sets your name for all repositories | Commits will show "Your Name" as author |
| `git config --global user.email "you@example.com"` | Sets your email globally | Commits will be signed with this email |
| `git config --list` | Shows all current Git configuration | Useful to verify settings |
| `git config --global init.defaultBranch main` | Sets default branch name to "main" instead of "master" | New repos start with `main` |

### 2. Creating Repositories
| Command | Explanation | Outcome |
|---------|-------------|---------|
| `git init` | Initializes a new Git repo in current folder | Creates hidden `.git/` directory |
| `git init <folder>` | Creates a new repo in specified folder | Same as above but in that folder |
| `git clone <url>` | Downloads a repository from remote | Creates folder with full history |
| `git clone <url> <name>` | Clone and rename the folder | e.g., `git clone https://github.com/torvalds/linux mylinux` |

### 3. Basic Workflow (Local)
| Command | Explanation | Outcome |
|---------|-------------|---------|
| `git status` | Shows current state of working directory & staging | Most used command |
| `git add <file>` | Stages a specific file for commit | File moves to staging area |
| `git add .` | Stages all changed/new files | Be careful in large projects |
| `git add -p` | Interactive staging (choose hunks) | Very powerful for clean commits |
| `git reset <file>` | Unstages a file (keeps changes in working dir) | Opposite of `git add` |
| `git reset --hard` | Discards all local changes (dangerous!) | Working dir = last commit |
| `git commit -m "Message"` | Records staged changes with message | Creates a new commit |
| `git commit --amend` | Modifies the last commit (message or files) | Rewrites history (careful with pushed commits) |

### 4. Viewing History & Changes
| Command | Explanation | Outcome |
|---------|-------------|---------|
| `git log` | Shows commit history | Full list with hashes, author, date |
| `git log --oneline` | Compact one-line per commit | Very popular |
| `git log --graph --all --decorate` | Beautiful branch visualization | Great for complex histories |
| `git diff` | Shows unstaged changes | What changed since last commit |
| `git diff --staged` | Shows staged changes | What will be committed |
| `git diff HEAD` | Shows all changes (staged + unstaged) | Full difference from last commit |
| `git show <commit>` | Shows details of a specific commit | Changes, message, author |

### 5. Branching & Merging
| Command | Explanation | Outcome |
|---------|-------------|---------|
| `git branch` | Lists local branches | Current branch marked with `*` |
| `git branch <name>` | Creates a new branch | Doesn't switch to it |
| `git checkout <branch>` | Switches to existing branch | (Git < 2.23) |
| `git switch <branch>` | Modern way to switch branches | Cleaner than checkout |
| `git switch -c <name>` | Creates and switches to new branch | Equivalent to `git checkout -b` |
| `git checkout -b <name>` | Old way: create + switch | Still widely used |
| `git branch -d <branch>` | Deletes a merged branch | Safe delete |
| `git branch -D <branch>` | Force deletes a branch | Even if not merged |
| `git merge <branch>` | Merges `<branch>` into current branch | Can create merge commit |
| `git merge --no-ff <branch>` | Forces a merge commit even if fast-forward possible | Better history readability |
| `git merge --abort` | Cancels a conflicted merge | Returns to pre-merge state |

### 6. Remote Repositories
| Command | Explanation | Outcome |
|---------|-------------|---------|
| `git remote -v` | Lists remote repositories with URLs | Shows origin fetch/push URLs |
| `git remote add origin <url>` | Adds a remote named "origin" | Usually done once |
| `git push origin <branch>` | Pushes branch to remote | e.g., `git push origin main` |
| `git push -u origin main` | Pushes and sets upstream tracking | Next time just `git push` works |
| `git pull` | Fetch + merge from remote | `git fetch` + `git merge` |
| `git pull --rebase` | Fetch + rebase instead of merge | Cleaner linear history |
| `git fetch` | Downloads latest from remote (no merge) | Safe way to see what’s new |
| `git push --force-with-lease` | Safer force push (recommended) | Won’t overwrite others’ work |
| `git push --force` | Dangerous! Overwrites remote history | Use only if you know what you're doing |

### 7. Stashing (Temporary Saves)
| Command | Explanation | Outcome |
|---------|-------------|---------|
| `git stash` | Saves current changes temporarily | Working dir becomes clean |
| `git stash save "message"` | Stash with descriptive message | Easier to identify later |
| `git stash list` | Shows all stashes | `stash@{0}`, `stash@{1}`, etc. |
| `git stash pop` | Applies latest stash and removes it | Combines apply + drop |
| `git stash apply` | Applies stash but keeps it | Safe if you want to reuse |
| `git stash drop stash@{1}` | Deletes a specific stash | Clean up old stashes |

### 8. Undoing Things (Important!)
| Command | Purpose | Safe? |
|---------|--------|-------|
| `git reset --soft HEAD~1` | Undo last commit, keep changes staged | Safe |
| `git reset HEAD~1` or `git reset --mixed HEAD~1` | Undo commit, unstage files, keep changes | Safe |
| `git reset --hard HEAD~1` | Completely delete last commit and changes | Dangerous |
| `git revert <commit>` | Creates new commit undoing a previous one | **Safest** for shared branches |
| `git checkout -- <file>` | Discards changes in a file | No recovery |
| `git restore <file>` | Modern way to discard changes (Git 2.23+) | Preferred |
| `git restore --staged <file>` | Unstage a file | Modern alternative to `git reset HEAD <file>` |

### 9. Tags
| Command | Explanation |
|--------|-----------|
| `git tag` | List all tags |
| `git tag v1.0.0` | Create lightweight tag |
| `git tag -a v1.0.0 -m "Release 1.0"` | Annotated tag (recommended) |
| `git push origin --tags` | Push all tags |
| `git tag -d v1.0.0` | Delete local tag |
| `git push origin :refs/tags/v1.0.0` | Delete remote tag |

### 10. Advanced / Power User Commands
| Command | Use Case |
|-------|---------|
| `git rebase <branch>` | Replay your commits on top of another branch |
| `git rebase -i HEAD~3` | Interactive rebase (squash, reorder, edit commits) |
| `git cherry-pick <commit>` | Apply a specific commit from another branch |
| `git reflog` | Shows history of HEAD movements (lifesaver!) |
| `git bisect` | Binary search to find which commit introduced a bug |
| `git blame <file>` | See who changed each line and when |
| `git grep "text"` | Super-fast search in entire codebase |

### Daily Workflow Example (Most Common)
```bash
git pull --rebase          # Get latest + stay clean
git switch -c feature-X    # New branch
# ... make changes ...
git add .
git commit -m "Add feature X"
git push -u origin feature-X
# Create PR on GitHub/GitLab
# After merge:
git switch main
git pull
git branch -d feature-X    # Clean up
```

