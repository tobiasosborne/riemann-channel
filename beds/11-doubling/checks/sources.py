"""Check the upstream declaration ranges used in the paper proof. Does not run Lean."""

from pathlib import Path
import re
import sys
import tarfile
from urllib.request import urlopen


REV = "72fead102f663d5c7a407964a13dc0cf9d977207"
BASE = f"grh-lean-{REV}/grh/src/"
URL = f"https://codeload.github.com/lsernau/grh-lean/tar.gz/{REV}"
REQUIRED = {
    "FieldsAndPlaces": ["New.Parameters", "q₂", "placeClass"],
    "AdmissibleData": ["levelPrime_modEq_one_q₂_sq", "logX₁_le_logB", "towerExp_le"],
    "Existence": ["eventually_exists_data"],
    "LabelsAndIndexTypes": ["IsPrimitivePolynomial", "mem_goodTuples", "chosenGL",
                            "mem_goodTupleFamilies", "isCentralProj_e₀"],
    "Rows": ["principalRep", "goodForms", "targetForms"],
    "LiftChains": ["q_eq_levelPrime"],
    "RowChain": ["lastLevelChar", "firstBlockLift", "lowerChain_principalRep"],
    "CuspidalType": ["sum_coeff_tupleIdem_radicalHom"],
    "PAdicGauge": ["weylGauge_mul_of_mem_integralAbove"],
    "ArchimedeanSize": ["goodProjTranslate_mem_integralForms"],
    "ShortAndEnough": ["divisibilityError_eq_zero", "coe_normalizedPoincare", "enough_forms",
                       "span_short_integralRamified_eq_top", "indexLe_of_mem_image_normalizedPoincare"],
    "TwistedLattice": ["integralVectors", "IndexLe"],
    "IntegralTargetForms": ["classAut_lastResidueLevel_eq_bot", "targetLattice",
                            "mem_integralVectors_targetLattice", "injective_lift_targetLattice"],
}


def main():
    directory = Path(__file__).resolve().parents[1]
    links = {}
    pattern = r"grh-lean/blob/([a-f0-9]+)/grh/src/(.*?\.lean)#L(\d+)-L(\d+)"
    for page in directory.glob("*.md"):
        for rev, path, start, end in re.findall(pattern, page.read_text()):
            assert rev == REV
            links.setdefault(BASE + path, []).append((int(start), int(end)))

    stream = open(sys.argv[1], "rb") if len(sys.argv) > 1 else urlopen(URL, timeout=90)
    checked = {}
    with stream, tarfile.open(fileobj=stream, mode="r|gz") as archive:
        for member in archive:
            if member.name not in links:
                continue
            lines = archive.extractfile(member).read().decode().splitlines()
            name = Path(member.name).stem
            snippets = []
            for start, end in links[member.name]:
                assert 1 <= start <= end <= len(lines)
                block = "\n".join(lines[start-1:end])
                assert any(key in block for key in REQUIRED[name]), (name, start, end)
                snippets.append(block)
            for key in REQUIRED[name]:
                assert any(key in block for block in snippets), (name, key)
            checked[name] = len(snippets)

    assert checked.keys() == REQUIRED.keys()
    assert sum(checked.values()) == sum(map(len, links.values()))
    print("revision", REV)
    print("PASS ", len(checked), "pinned files,", sum(checked.values()), "linked line ranges,",
          sum(map(len, REQUIRED.values())), "source markers")


if __name__ == "__main__":
    main()
