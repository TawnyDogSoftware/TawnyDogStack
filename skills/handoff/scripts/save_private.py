"""Save a private UTF-8 handoff from stdin. Only print a verified snapshot path."""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import sys
import tempfile


def private_directory(project, workstream):
    if os.name != "posix":
        raise ValueError("Private directory permissions unavailable")
    parts = project.split("/")
    if len(parts) < 2 or any(not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", item)
                             for item in [*parts, workstream]):
        raise ValueError("Use a project path and a single safe workstream slug")

    home = Path.home()
    if not home.is_absolute():
        raise ValueError("Missing absolute home directory")
    home = home.resolve(strict=True)
    path = home / ".tawnydogstack" / "handoffs" / project / workstream
    if Path.cwd() in path.parents or path == Path.cwd():
        raise ValueError("Private destination inside the workspace")
    for ancestor in (*reversed(path.parents), path):
        if ancestor != home and home in ancestor.parents and ancestor.is_symlink():
            raise ValueError("Refusing a redirected private directory")
        if (ancestor / ".git").exists() or (ancestor / ".git").is_symlink():
            raise ValueError("Private destination inside a repository")
    base = home
    for part in path.relative_to(home).parts:
        base /= part
        base.mkdir(mode=0o700, exist_ok=True)
        info = base.lstat()
        if base.is_symlink() or info.st_uid != os.getuid() or info.st_mode & 0o022:
            raise ValueError("Unsafe private directory ownership or permissions")
    if path.stat().st_mode & 0o077:
        raise ValueError("The workstream directory must be private")
    return path


def save(project, workstream, summary, body):
    if "{{snapshot}}" not in body or not body.replace("{{snapshot}}", "").strip():
        raise ValueError("Supply the handoff with a {{snapshot}} reference")
    if not summary.strip() or len(summary.splitlines()) != 1:
        raise ValueError("Supply a one-line summary")
    directory = private_directory(project, workstream)
    import fcntl

    # Serialize writers for this workstream, including the latest pointer update.
    lock = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        index = directory / "latest.md"
        if index.is_symlink() or (index.exists() and not index.is_file()):
            raise ValueError("Invalid latest index")
        now = datetime.now(timezone.utc)
        target = directory / now.strftime("%Y-%m-%dT%H%M%S.%fZ.md")
        payload = body.replace("{{snapshot}}", str(target)).encode("utf-8")
        with tempfile.TemporaryDirectory(dir=directory) as temp:
            draft = Path(temp) / "snapshot"
            draft.write_bytes(payload)
            draft.chmod(0o600)
            # An exclusive link makes the complete snapshot visible without overwriting history.
            os.link(draft, target)
            if target.read_bytes() != payload:
                raise ValueError("Snapshot verification failed")
            pointer = Path(temp) / "index"
            link = f"[{now.date()}]({target.name}) — {summary.strip()}\n"
            pointer.write_text(link, encoding="utf-8")
            pointer.chmod(0o600)
            pointer.replace(index)
            if index.read_text(encoding="utf-8") != link:
                raise ValueError("Index verification failed")
        return target
    finally:
        os.close(lock)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("project", "workstream", "summary"):
        parser.add_argument(argument)
    args = parser.parse_args()
    os.umask(0o077)
    try:
        print(save(args.project, args.workstream, args.summary, sys.stdin.buffer.read().decode("utf-8")))
    except (OSError, ValueError, ImportError) as error:
        sys.exit(f"Private save unconfirmed ({error}). Return the handoff in chat. Do not retry elsewhere.")
