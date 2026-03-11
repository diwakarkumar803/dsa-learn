import subprocess
import sys
import json

PREAMBLE = '''
import sys as _sys
import builtins as _builtins

_original_import = _builtins.__import__

def _safe_import(name, *args, **kwargs):
    BLOCKED_MODULES = {
        'os', 'subprocess', 'socket', 'requests',
        'urllib', 'http', 'ftplib', 'smtplib', 'pathlib',
        'shutil', 'glob', 'tempfile', 'importlib', 'ctypes',
        'multiprocessing', 'threading', 'signal',
        'pty', 'tty', 'termios', 'fcntl', 'pwd', 'grp',
    }
    module_name = name.split('.')[0]
    if module_name in BLOCKED_MODULES:
        raise ImportError(f"Module '{name}' is not allowed in this environment.")
    return _original_import(name, *args, **kwargs)

_builtins.__import__ = _safe_import

def _blocked_open(*args, **kwargs):
    raise PermissionError("File I/O is not allowed in this environment.")

_builtins.open = _blocked_open
'''

LINKED_LIST_PROBE = '''
import json as _json

_viz_result = {"type": "linked_list", "nodes": [], "error": None}
try:
    _candidate = None
    _checked_vars = set()
    for _name, _obj in list(globals().items()):
        if _name.startswith('_'): continue
        if callable(_obj) and isinstance(_obj, type): continue
        if hasattr(_obj, 'head'):
            _candidate = getattr(_obj, 'head')
            break
        if hasattr(_obj, 'next') and not callable(_obj) and not isinstance(_obj, (str, int, float, list, dict, set, tuple)):
            _candidate = _obj
            break

    if _candidate is not None:
        _node = _candidate
        _steps = 0
        while _node is not None and _steps < 50:
            _val = None
            for _attr in ('val', 'data', 'value', 'item'):
                if hasattr(_node, _attr):
                    _val = getattr(_node, _attr)
                    break
            if _val is None:
                _val = repr(_node)
            _viz_result["nodes"].append(_val)
            _node = getattr(_node, 'next', None)
            _steps += 1
        if _steps >= 50:
            _viz_result["error"] = "List truncated at 50 nodes (possible cycle?)"
except Exception as _e:
    _viz_result["error"] = str(_e)

print(f"__VIZ__{_json.dumps(_viz_result)}", flush=True)
'''

STACK_PROBE = '''
import json as _json

_viz_result = {"type": "stack", "items": [], "error": None}
try:
    _found = False
    for _name, _obj in list(globals().items()):
        if _name.startswith('_'): continue
        if isinstance(_obj, list) and _name.lower() in ('stack', 's', 'st', 'my_stack', 'mystack'):
            _viz_result["items"] = [str(x) for x in _obj[-30:]]
            _found = True
            break
        for _attr in ('_data', 'items', 'stack', '_stack', '_items', '_list', 'data'):
            if hasattr(_obj, _attr):
                _inner = getattr(_obj, _attr)
                if isinstance(_inner, list):
                    _viz_result["items"] = [str(x) for x in _inner[-30:]]
                    _found = True
                    break
        if _found:
            break
    if not _found:
        for _name, _obj in list(globals().items()):
            if _name.startswith('_'): continue
            if isinstance(_obj, list):
                _viz_result["items"] = [str(x) for x in _obj[-30:]]
                break
except Exception as _e:
    _viz_result["error"] = str(_e)

print(f"__VIZ__{_json.dumps(_viz_result)}", flush=True)
'''

QUEUE_PROBE = '''
import json as _json

_viz_result = {"type": "queue", "items": [], "error": None}
try:
    _found = False
    for _name, _obj in list(globals().items()):
        if _name.startswith('_'): continue
        if isinstance(_obj, list) and _name.lower() in ('queue', 'q', 'qu', 'my_queue', 'myqueue'):
            _viz_result["items"] = [str(x) for x in _obj[:30]]
            _found = True
            break
        for _attr in ('_data', 'items', 'queue', '_queue', '_items', '_list', 'data'):
            if hasattr(_obj, _attr):
                _inner = getattr(_obj, _attr)
                if isinstance(_inner, list):
                    _viz_result["items"] = [str(x) for x in _inner[:30]]
                    _found = True
                    break
        if not _found:
            try:
                from collections import deque as _deque
                if isinstance(_obj, _deque):
                    _viz_result["items"] = [str(x) for x in list(_obj)[:30]]
                    _found = True
            except Exception:
                pass
        if _found:
            break
    if not _found:
        for _name, _obj in list(globals().items()):
            if _name.startswith('_'): continue
            if isinstance(_obj, list):
                _viz_result["items"] = [str(x) for x in _obj[:30]]
                break
except Exception as _e:
    _viz_result["error"] = str(_e)

print(f"__VIZ__{_json.dumps(_viz_result)}", flush=True)
'''

PROBES = {
    "linked_list": LINKED_LIST_PROBE,
    "stack": STACK_PROBE,
    "queue": QUEUE_PROBE,
}


def run_code(user_code: str, ds_type: str) -> dict:
    probe = PROBES.get(ds_type, "")
    full_code = PREAMBLE + "\n" + user_code + "\n" + probe

    try:
        result = subprocess.run(
            [sys.executable, "-c", full_code],
            capture_output=True,
            text=True,
            timeout=5,
            stdin=subprocess.DEVNULL,
        )

        raw_stdout = result.stdout
        stderr = result.stderr

        user_stdout = raw_stdout
        viz_data = None

        if "__VIZ__" in raw_stdout:
            parts = raw_stdout.split("__VIZ__", 1)
            user_stdout = parts[0]
            try:
                viz_data = json.loads(parts[1].strip())
            except json.JSONDecodeError:
                viz_data = None

        return {
            "stdout": user_stdout,
            "stderr": stderr,
            "timed_out": False,
            "exit_code": result.returncode,
            "viz_data": viz_data,
        }

    except subprocess.TimeoutExpired:
        return {
            "stdout": "",
            "stderr": "Execution timed out (5 second limit reached).",
            "timed_out": True,
            "exit_code": -1,
            "viz_data": None,
        }
    except Exception as e:
        return {
            "stdout": "",
            "stderr": f"Execution error: {str(e)}",
            "timed_out": False,
            "exit_code": -1,
            "viz_data": None,
        }
