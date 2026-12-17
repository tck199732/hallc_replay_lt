#!/usr/bin/env python
import pathlib
import subprocess
import shlex
from typing import Mapping, Sequence, Optional


def count_user_jobs(user: Optional[str] = None) -> int:
    """Return the number of queued or running Slurm jobs for a user."""
    if user is None:
        command = "squeue -u $USER --noheader | wc -l"
    else:
        command = f"squeue -u {user} --noheader | wc -l"

    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "Failed to query Slurm queue.")
    return int(result.stdout.strip())


def format_program_settings(program_settings: Mapping[str, object]) -> str:
    """Format CLI options into a shell-friendly multiline argument string."""
    parts: list[str] = []
    for key, value in program_settings.items():
        if value is None:
            continue
        if isinstance(value, bool):
            if value:
                parts.append(str(key))
            continue
        if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
            values = " ".join(shlex.quote(str(item)) for item in value)
            parts.append(f"{key} {values}")
            continue
        parts.append(f"{key} {shlex.quote(str(value))}")
    return " \\\n\t".join(parts)


def submit_sbatch_script(
    *,
    command: str,
    sbatch_settings: Mapping[str, object],
    sbatch_path: pathlib.Path,
    root_dir: pathlib.Path,
    out_dir: Optional[pathlib.Path] = None,
    debug: bool = False,
) -> bool:
    """Write and optionally submit an sbatch script."""
    root_dir = pathlib.Path(root_dir)
    sbatch_path = pathlib.Path(sbatch_path)
    out_dir = pathlib.Path(out_dir) if out_dir is not None else sbatch_path.parent

    out_dir.mkdir(parents=True, exist_ok=True)
    sbatch_path.parent.mkdir(parents=True, exist_ok=True)

    write_sbatch_script(
        command=command,
        sbatch_settings=sbatch_settings,
        path=sbatch_path,
        root_dir=root_dir,
    )

    if debug:
        print(f"Debug mode: sbatch script written to {sbatch_path}")
        return True

    result = subprocess.run(
        ["sbatch", str(sbatch_path.absolute())],
        text=True,
        capture_output=True,
        cwd=out_dir,
    )
    if result.returncode != 0:
        print(f"sbatch failed for script {sbatch_path}")
        if result.stdout:
            print(result.stdout.strip())
        if result.stderr:
            print(result.stderr.strip())
        return False

    if result.stdout:
        print(result.stdout.strip())
    return True


def write_sbatch_script(
    *,
    command: str,
    sbatch_settings: Mapping[str, object],
    path: pathlib.Path,
    root_dir: pathlib.Path,
) -> None:
    """Write an sbatch shell script to disk."""
    path = pathlib.Path(path)
    root_dir = pathlib.Path(root_dir)

    sbatch_headers = "\n".join(
        f"#SBATCH --{key}={value}" for key, value in sbatch_settings.items()
    )
    sb_script = "\n".join(
        [
            "#!/bin/bash",
            sbatch_headers,
            "date",
            f"cd {shlex.quote(str(root_dir))}",
            command,
            "scontrol show job $SLURM_JOB_ID",
            "seff $SLURM_JOB_ID",
        ]
    )
    path.write_text(sb_script)
