#!/usr/bin/env python3
"""
Read-only cryptographic integrity verifier for promoted weft-qec confirmatory assets.

Checks exact SHA256 parity of all 21 locked/confirmatory/governance artifacts against
the audited ojr-projects/weft-hillclimb@15e04c8 digests, and verifies that zero files
matching permanently sealed external vault tokens exist under the repository root.
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

LOCKED_CONFIRMATORY_SHA256 = {
    "splits/SPLIT_PROTOCOL.md": "dd1178221ec19d16428039d5c33a29d581d00385ca8b054afd165ffaf61ee6c1",
    "splits/VAULT_FINAL_PREREG.md": "20a2b21d53556a7406cfeb22c1feb02216ef7ee4917faf16161a064076ed5555",
    "scripts/vault_guard.py": "899818240312b6bf6093c6b2b61d38e81cb1967b712a6680fa2af22781c1123f",
    "scripts/willow_io.py": "c3fd2d8ed8b4ee81f8e1a8ab046649c96137e8eff909f43891796427bf945055",
    "scripts/weft_qec_core.py": "7485b13568314d90c09b0a8fe6404552aa92de195b0c04baf3efbb103b5f7114",
    "scripts/v02_willow_dev_probe.py": "df6242218cf0c31b7e3e0a90d4d625adebf890be6628a52bd0cf5203f5e610e0",
    "scripts/v03_willow_hyperedge_tomography.py": "9b141b3bcb4c257338ab2f611bd4f0818f2dff7a2a7eea801c490b6f44823d62",
    "scripts/v04_willow_audit_polish.py": "63c87f2689943a4bcd9e733e5980a77c6de0baf0915d36120e10fdc9233afe6f",
    "scripts/v05_willow_dev_unified.py": "f5c2eb9804b6131799f2957c3ff2d8f09e25e7d13624711e500a0e538a02c3d3",
    "scripts/run_vault_final_audit3.py": "bdbbe58999c20c2ebcd0134090e4ef5ad8aca52e6d2f87dc6bac04075019b55a",
    "results/frozen_dev_manifest_v05.json": "7d897f9da4ac317912d829f288eb24d82bed912794ae24d781927b7134ddbfcf",
    "splits/LOCK_VAULT_FINAL_SHA256.txt": "2c022d56cc475c68189293cc0530a64ec5a53e2f496b52f4ac3ba565169a613c",
    "splits/VAL_DEV_PREREG.md": "e0f7d2dde59d149a4ab8b6b369fbe84c5cc8cf61dbd196bc9b6b33d6a7a3cbc3",
    "splits/LOCK_SHA256.txt": "6852431ff47ccba431c3500e94e1d8f250dd4345d9b31d802201a746de67ebba",
    "scripts/run_val_dev_audit2.py": "780c6a628903e67a37d07cb82d0e4e47415d230fae7a6662e5c75603027db0cc",
    "results/val_dev_audit2_results.json": "2a632ca96ba20fc10d9a1dee42f77c81a67e2c89ce4340c46ac51578c0c96c7c",
    "results/val_dev_audit2_sidecar.json": "74ca1d64aa115b07a87070fd2079a9b8665c9c865f70d01e8886dd735baf555e",
    "results/vault_final_audit3_results.json": "aa43fefc88074ced20c2b5bee4a95be2dc07ecad5e4932962945d3d5fc318183",
    "results/vault_final_audit3_sidecar.json": "e274d853d45a362bc8f6f621c946085db4d930492fc5e80ed18800d50d766898",
    "results/manuscript_plot_cache_raw_diagnostics.json": "37b52f6d4668c332fe0bcdb186c4840fe0d2d592a5fa5f8f829ae199ec1fef91",
    "docs/audit/AUDIT_LOG_UPSTREAM_TRACK12.md": "7701f75e02e125ebe901724ece25d0367650c71adecc1b2afc9f6c61d792ec02",
}

FORBIDDEN_EXTERNAL_SEAL_TOKENS = ("72q", "6804040", "repetition", "obs_flips")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ok = 0
    total = len(LOCKED_CONFIRMATORY_SHA256)
    for rel, expected in LOCKED_CONFIRMATORY_SHA256.items():
        path = ROOT / rel
        if not path.is_file():
            print(f"[FAIL] {rel}: MISSING ({path})")
            continue
        actual = sha256_file(path)
        if actual == expected:
            print(f"[PASS] {rel}: {actual[:12]}...")
            ok += 1
        else:
            print(f"[FAIL] {rel}: expected {expected}, got {actual}")

    sealed_hits: list[str] = []
    for p in ROOT.rglob("*"):
        if ".git" in p.parts:
            continue
        low = p.relative_to(ROOT).as_posix().lower()
        if any(tok in low for tok in FORBIDDEN_EXTERNAL_SEAL_TOKENS):
            sealed_hits.append(low)

    print(f"\nSummary: {ok}/{total} SHA256 checks matched.")
    print(f"Sealed external-vault filename scan: {len(sealed_hits)} files found.")
    if sealed_hits:
        for hit in sealed_hits:
            print(f"  [FAIL] sealed token in filename: {hit}")
        return 1
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
