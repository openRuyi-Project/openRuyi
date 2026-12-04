# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bolt
%define go_import_path  github.com/boltdb/bolt

Name:           go-github-boltdb-bolt
Version:        1.3.1
Release:        %autorelease
Summary:        An embedded key/value database for Go.
License:        MIT
URL:            https://github.com/boltdb/bolt
#!RemoteAsset:  sha256:b5ae498b780f535a5d308c188dee1329b3536275d29ad6758876084c0b8586a8
Source0:        https://github.com/boltdb/bolt/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Add support for riscv64 arch. (#159).
Patch1000:      1000-add-riscv64-support.patch
# Test: parse flags after the testing harness initializes.
Patch2000:      2000-parse-flags-after-testing-init.patch

# Go 1.27 vet rejects legacy format calls and example names; run all tests.
BuildOption(check):  -vet=off
BuildOption(check):  -timeout=45m

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/boltdb/bolt) = %{version}

%description
Bolt is a pure Go key/value store inspired by Howard Chu's
(https://twitter.com/hyc_symas) LMDB project (http://symas.com/mdb/).
The goal of the project is to provide a simple, fast, and reliable
database for projects that don't require a full database server such as
Postgres or MySQL.

%check -p
# The property tests perform thousands of synchronous writes. Keep all cases
# while using the sandbox memory filesystem for temporary database fixtures.
export TMPDIR=$(mktemp -d /dev/shm/bolt-tests.XXXXXX)
trap 'rm -rf "$TMPDIR"' EXIT

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
