"""Path-containment helper shared by the simulation-directory resolvers.

A simulation_id comes from the request path, so joining it into a base dir with
a bare os.path.join lets "../.." escape the simulation root (path traversal).
contained_join resolves the target and rejects anything outside the base.
"""
import os


def contained_join(base: str, segment: str) -> str:
    """Join base/segment, rejecting a segment that escapes base."""
    base_real = os.path.realpath(base)
    target = os.path.realpath(os.path.join(base_real, segment))
    if target != base_real and not target.startswith(base_real + os.sep):
        raise ValueError(f"path escapes simulation root: {segment!r}")
    return target


if __name__ == "__main__":
    import tempfile
    b = tempfile.mkdtemp()
    assert contained_join(b, "sim123").startswith(os.path.realpath(b))
    for bad in ["../etc", "../../x", "a/../../b", os.path.join("..", "..", "y")]:
        try:
            contained_join(b, bad)
            raise SystemExit(f"FAIL: {bad!r} was not rejected")
        except ValueError:
            pass
    print("contained_join self-check OK")
