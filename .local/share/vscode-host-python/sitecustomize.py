import os
import site
import sys

_helper_dir = os.path.dirname(os.path.abspath(__file__))
sys.path[:] = [
    p for p in sys.path if p == "" or os.path.abspath(p) != _helper_dir
]

_pypath = os.environ.get("PYTHONPATH", "")
if _pypath:
    _parts = [
        p for p in _pypath.split(os.pathsep)
        if p and os.path.abspath(p) != _helper_dir
    ]
    if _parts:
        os.environ["PYTHONPATH"] = os.pathsep.join(_parts)
    else:
        os.environ.pop("PYTHONPATH", None)

if os.environ.get("_VSCODE_FLATPAK_HOST_PYTHON"):
    sys.executable = os.environ["_VSCODE_FLATPAK_HOST_PYTHON"]
    try:
        _user_site = site.getusersitepackages()
        if _user_site and os.path.isdir(_user_site) and _user_site not in sys.path:
            sys.path.append(_user_site)
    except Exception:
        pass
    for _p in list(sys.path):
        if _p.startswith("/usr/"):
            _host_p = "/run/host" + _p
            if _host_p not in sys.path:
                sys.path.append(_host_p)
