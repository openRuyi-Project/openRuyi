# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           monogok
%define go_import_path  github.com/bradfitz/monogok
%define commit_id b1eef977b41fb9ff56a253a408dfdf734bf7d818
%define systemd_version 261.1
%define boot_commit     691b1044c174c1bf511575aa1e54e9d5b7e2e7ea

Name:           monogok
Version:        0+git20260630.b1eef97
Release:        %autorelease
Summary:        Build gokrazy appliance images from Go modules
License:        BSD-3-Clause AND LGPL-2.1-or-later AND GPL-3.0-or-later AND LicenseRef-alg-sha1-public-domain
URL:            https://github.com/bradfitz/monogok
#!RemoteAsset:  sha256:fb8ae58dc92cc03e02852726cd319a1857f3669ab43c60190621249fc393a54d
Source0:        https://github.com/bradfitz/monogok/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
#!RemoteAsset:  sha256:f9b9da1103d1714703503d1746971ccbeeae945663ef3ede3b7348169b5df064
Source1:        https://github.com/systemd/systemd/archive/refs/tags/v%{systemd_version}.tar.gz#/systemd-%{systemd_version}.tar.gz
#!RemoteAsset:  sha256:b7452aa75bb48e7dc9a40f9504cb3789ff85b3b47ddddb7d6ab4e401a63b4721
Source2:        https://github.com/gokrazy/internal/archive/%{boot_commit}.tar.gz#/gokrazy-internal-%{boot_commit}.tar.gz
Source3:        build-systemd-boot.py
Source4:        COPYING.mbr
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  clang
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  nasm
BuildRequires:  python3
BuildRequires:  python3dist(pefile)
BuildRequires:  python3dist(pyelftools)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(golang.org/x/crypto/x509roots/fallback)
BuildRequires:  go(golang.org/x/sync/errgroup)
BuildRequires:  go(golang.org/x/sys/unix)

Requires:       go
Requires:       sudo

%description
Monogok builds and deploys gokrazy appliance images from a Go monorepo.

%package     -n go-github-bradfitz-monogok
Summary:        Go source for monogok
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/spf13/cobra)
Requires:       go(golang.org/x/crypto/x509roots/fallback)
Requires:       go(golang.org/x/sync/errgroup)
Requires:       go(golang.org/x/sys/unix)

%description -n go-github-bradfitz-monogok
Monogok provides image construction and deployment helpers for building
gokrazy appliances from a Go monorepo.

%prep -a
tar -xf %{SOURCE1} -C %{_builddir}
tar -xf %{SOURCE2} -C %{_builddir}
cp %{_builddir}/internal-%{boot_commit}/mbr/bootloader.asm internal/mbr/
cp %{SOURCE4} COPYING.mbr
cp %{_builddir}/systemd-%{systemd_version}/LICENSE.LGPL2.1 COPYING.systemd-boot
cp %{_builddir}/systemd-%{systemd_version}/LICENSES/BSD-3-Clause.txt COPYING.systemd-bsd
cp %{_builddir}/systemd-%{systemd_version}/LICENSES/alg-sha1-public-domain.txt COPYING.systemd-sha1

%build
# Rebuild the image payloads; do not embed upstream's precompiled bootloaders.
python3 %{SOURCE3} %{_builddir}/systemd-%{systemd_version} %{_builddir}/efi-build
cp %{_builddir}/efi-build/systemd-boot*.efi internal/systemdboot/
nasm -f elf32 internal/mbr/bootloader.asm -o %{_builddir}/bootloader.o
ld.lld -melf_i386 --image-base=0 -Ttext=0x7c00 --entry=0x7c00 \
    %{_builddir}/bootloader.o -o %{_builddir}/bootloader.elf
llvm-objcopy -O binary %{_builddir}/bootloader.elf %{_builddir}/bootloader.img
# NASM 3 reverses two equivalent 0x66/0x67 prefix pairs. Verify every decoded
# instruction/address and the fixed-size boot parameter area before embedding.
python3 - internal/mbr/bootloader.img %{_builddir}/bootloader.img <<'PY'
from pathlib import Path
import subprocess
import sys

original, rebuilt = (Path(p) for p in sys.argv[1:])
assert len(original.read_bytes()) == len(rebuilt.read_bytes()) == 440
assert original.read_bytes()[432:] == rebuilt.read_bytes()[432:]

def instructions(path):
    text = subprocess.check_output(['ndisasm', '-b', '16', '-o', '0x7c00', str(path)], text=True)
    rows = [line.split() for line in text.splitlines()]
    return [(row[0], row[2:]) for row in rows]

assert instructions(original) == instructions(rebuilt)
PY
cp %{_builddir}/bootloader.img internal/mbr/bootloader.img
%go_prep
%go_common
export GOTOOLCHAIN=local
install -d %{_builddir}/program-bin
go build -v -buildmode=pie -trimpath -o %{_builddir}/program-bin/%{name} %{go_import_path}/cmd/monogok

%install
install -Dpm0755 %{_builddir}/program-bin/%{name} %{buildroot}%{_bindir}/%{name}
%buildsystem_golangmodules_install

%check -p
%{buildroot}%{_bindir}/%{name} --help

%files
%doc README.md
%license LICENSE COPYING.mbr COPYING.systemd-boot COPYING.systemd-bsd COPYING.systemd-sha1
%{_bindir}/%{name}

%files -n go-github-bradfitz-monogok
%doc README.md
%license LICENSE COPYING.mbr COPYING.systemd-boot COPYING.systemd-bsd COPYING.systemd-sha1
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
