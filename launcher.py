import os
import pathlib
import subprocess
import sys
import tempfile
import webbrowser


def resource_path(rel):
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, rel)


def find_edge():
    candidates = [
        os.path.expandvars(r"%PROGRAMFILES(X86)%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%PROGRAMFILES%\Microsoft\Edge\Application\msedge.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\Application\msedge.exe"),
    ]
    return next((p for p in candidates if os.path.isfile(p)), None)


def main():
    html = pathlib.Path(resource_path("matrix_live.html"))
    if not html.is_file():
        return

    edge = find_edge()
    if not edge:
        webbrowser.open(html.as_uri())
        return

    base = os.environ.get("LOCALAPPDATA") or tempfile.gettempdir()
    profile = os.path.join(base, "LifeCountdownMatrix", "edge-profile")
    os.makedirs(profile, exist_ok=True)

    args = [
        edge,
        "--app=" + html.as_uri(),
        "--start-fullscreen",
        "--new-window",
        "--user-data-dir=" + profile,
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-features=Translate,TranslateUI",
        "--disable-extensions",
        "--hide-scrollbars",
    ]
    subprocess.Popen(args, close_fds=True)


if __name__ == "__main__":
    main()
