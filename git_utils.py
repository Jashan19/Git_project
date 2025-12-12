from git import Repo

repo = Repo(".")

def get_changed_files():
    changed_files = [item.a_path for item in repo.index.diff(None)]
    untracked_files = repo.untracked_files
    return changed_files + untracked_files
def stage_files(files):
    repo.index.add(files)

def unstage_files(files):
    repo.index.reset(files=files)
def commit_changes(message):
    repo.index.commit(message)
def undo_last_commit():
    repo.git.reset('HEAD~1', soft=True)  # keeps changes staged

import subprocess
import os

def get_remote_url():
    result = subprocess.run(
        ["git", "remote", "get-url", "origin"],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        return result.stdout.strip()
    return None


def set_remote(url):
    subprocess.run(["git", "remote", "add", "origin", url])
    print("Remote added:", url)


def push_changes(branch="main"):
    result = subprocess.run(
        ["git", "push", "-u", "origin", branch],
        capture_output=True,
        text=True
    )
    if result.returncode == 0:
        print("Pushed successfully!")
    else:
        print("Push failed:")
        print(result.stderr)


def get_current_branch():
    result = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()


def get_repo_name():
    return os.path.basename(os.getcwd())
