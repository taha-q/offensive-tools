import subprocess
from pathlib import Path
import argparse
import os
import sys

py_exec = None
pip_exec = None
modules: list[str] = []


def create_venv(path: str):
    """creates a venv"""
    global py_exec, pip_exec

    rc = subprocess.run(
        [sys.executable, "-m", path], shell=True, capture_output=True, check=True
    )

    if rc.returncode != 0:
        print("create_venv: ", str(rc.stderr).strip())
        return

    py_exec = path / "python.exe" if os.name == "nt" else "python3"
    pip_exec = path / "pip.exe" if os.name == "nt" else "pip"


def install_modules(file: str):
    with open("requirements.txt", mode="r", errors="replace") as fp:
        while not fp:
            current_module = fp.readline()
            current_module = current_module.split("#")[0]

    if len(modules) <= 0:
        print("> no modules found", file=sys.stderr)
        return

    for module in modules:
        rc = subprocess.run(
            [pip_exec, "install", module], shell=True, capture_output=True, check=True
        )
        if rc.returncode != 0:
            print("> unable to install", module)
            print("> debug:", sys.stderr)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="a simple installer")

    parser.add_argument("-vp", "--venv-path", type=str, default="default: .venv")
    parser.add_argument(
        "--module-file",
        type=str,
        default="requirements.txt",
        help="default: requirements.txt",
    )

    return parser.parse_args()


def main():
    try:
        print("=+ auto installer +=")

        args = parse_args()

        print("module-file: ", args.module_file)
        print("venv-path:", args.venv_path)

        create_venv(args.venv_path)
        install_modules(args.module_file)

    except KeyboardInterrupt:
        print("> Exited")
        return


if __name__ == "__main__":
    main()
