"""Check module reachability in the pinned public Lean sources, without extraction.

Run with Python 3 and internet access, or supply a path to the GitHub tar.gz.
This tests the source graph only. It does not check Lean proofs or external packages.
"""
import re
import sys
import tarfile
from urllib.request import urlopen


REV = "72fead102f663d5c7a407964a13dc0cf9d977207"
URL = f"https://codeload.github.com/lsernau/grh-lean/tar.gz/{REV}"
ROOT = f"grh-lean-{REV}/grh/src/"
INPUTS = [
    "New.Reduction.ShortAndEnough",
    "New.Determinant.Twist.LongForms",
    "New.Reduction.PrimeSums",
    "New.Reduction.Data.Existence",
    "New.Reduction.Zeros.PrimeNumberTheorem",
]
EXCLUDED = [
    "New.Reduction.MainInequality",
    "New.Reduction.OneSidedBound",
    "New.Reduction.Zeros.Criterion",
    "Lib.Analytic.Landau",
    "Lib.Analytic.QuadraticTwist",
    "Main",
]


def sources():
    stream = open(sys.argv[1], "rb") if len(sys.argv) > 1 else urlopen(URL, timeout=90)
    with stream, tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for member in archive:
            path = member.name
            if member.isfile() and path.startswith(ROOT) and path.endswith(".lean"):
                name = path[len(ROOT):-5].replace("/", ".")
                yield name, archive.extractfile(member).read().decode("utf-8")


def imports(source):
    # This revision uses one unqualified "import Module.Name" per line.
    # Count lines even in comments to err on the side of extra edges.
    edges = set()
    for line in source.splitlines():
        if re.match(r"^\s*(?:(?:public|private|meta)\s+)*import\b", line):
            keyword, name = line.split()
            assert keyword == "import", line
            edges.add(name)
    return edges


def reachable(graph, roots):
    todo, seen = list(roots), set()
    while todo:
        node = todo.pop()
        if node not in seen:
            seen.add(node)
            todo.extend(graph[node])
    return seen


def main():
    graph = {name: imports(source) for name, source in sources()}
    external = set().union(*graph.values()) - graph.keys()
    assert not any(e.startswith(("Lib.", "New.")) for e in external)
    print("revision", REV)
    print("project modules", len(graph))
    print("external import roots", sorted({e.split(".")[0] for e in external}))
    internal = {k: v - external for k, v in graph.items()}
    for name in INPUTS:
        print("reachable including self", name, len(reachable(internal, [name])))
    closure = reachable(internal, INPUTS)
    print("combined closure", len(closure))
    for name in EXCLUDED:
        assert name in graph and name not in closure, name
        print("outside closure", name)
    # Check that the graph sees the two essential geometric branches.
    for name in ["New.Reduction.Lattices.TwistedLattice", "New.Determinant.Chain.NormOfChain",
                 "New.UpperBound.Divisibility.LocalDivisibility",
                 "New.Spanning.SecondMoment.SpanningTheorem", "New.Congruences.FitTwistsExist"]:
        assert name in closure, name
        print("inside closure", name)
    assert "New.Reduction.Zeros.Criterion" in reachable(internal, ["New.Reduction.OneSidedBound"])
    print("control passed: OneSidedBound reaches Criterion")


if __name__ == "__main__":
    main()
