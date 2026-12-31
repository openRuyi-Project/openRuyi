#!/usr/bin/env python3
# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-License-Identifier: MulanPSL-2.0

"""Collect notices for the web libraries in the upstream VMUI bundle."""

import base64
from collections import deque
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import sys
import tarfile
import urllib.request


def resolve(packages, parent, dependency):
    path = PurePosixPath(parent)
    for base in (path, *path.parents):
        if base.name == "node_modules":
            continue
        candidate = str(base / "node_modules" / dependency)
        if candidate in packages:
            return candidate
    return None


def collect(lockfile):
    packages = json.loads(lockfile.read_text())["packages"]
    # Vite runs the build and does not ship as part of the application.
    roots = set(packages[""]["dependencies"]) - {"vite"}
    pending = deque(resolve(packages, "", name) for name in sorted(roots))
    checked = set()
    while pending:
        package_path = pending.popleft()
        if package_path in checked:
            continue
        checked.add(package_path)
        package = packages[package_path]
        for dependency in package.get("dependencies", {}):
            pending.append(resolve(packages, package_path, dependency))
        for dependency in package.get("peerDependencies", {}):
            if not package.get("peerDependenciesMeta", {}).get(dependency, {}).get("optional"):
                pending.append(resolve(packages, package_path, dependency))
        source = package["resolved"]
        algorithm, checksum = package["integrity"].split("-", 1)
        with urllib.request.urlopen(source, timeout=30) as response:
            payload = response.read()
        if hashlib.new(algorithm, payload).digest() != base64.b64decode(checksum):
            raise ValueError(f"Unexpected checksum for {source}")
        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz") as archive:
            for member in sorted(archive.getmembers(), key=lambda item: item.name):
                path = PurePosixPath(member.name)
                if member.isfile() and path.parent == PurePosixPath("package") and (
                    path.name.upper().startswith(("LICENSE", "COPYING", "NOTICE"))
                ):
                    text = archive.extractfile(member).read().decode("utf-8-sig")
                    notice = "\n".join(line.rstrip() for line in text.splitlines()).strip()
                    yield package_path, package["version"], path.name, notice


if __name__ == "__main__":
    notices = sorted(set(collect(Path(sys.argv[1]))))
    print("\n\n".join(
        f"===== {package} {version} {filename} =====\n{notice}"
        for package, version, filename, notice in notices
    ))
