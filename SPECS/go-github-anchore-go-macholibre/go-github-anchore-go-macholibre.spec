# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-macholibre
%define go_import_path  github.com/anchore/go-macholibre
%define commit_id       807da7ad23317f2841a5e57326087eb027037db3

Name:           go-github-anchore-go-macholibre
Version:        0+git20250320.807da7a
Release:        %autorelease
Summary:        Go library for github.com/anchore/go-macholibre
License:        Apache-2.0
URL:            https://github.com/anchore/go-macholibre
#!RemoteAsset:  sha256:d6333462cde40ca29717ff63c0d87329e8088deba6116c85c9d4828cd55659ff
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n go-macholibre-%{commit_id}
# Upstream tarball stores test-fixtures/assets/* as Git LFS pointers rather than binary payloads.
BuildOption(check):  -skip '^TestExtractBinariesTo$/^extract_binaries_from_universal_binary$|^TestExtractReaders$/^extract_binaries_from_universal_binary$|^TestPackageUniversalBinary$/^repackage_binaries_from_universal_binary$|^TestIsUniversalMachoBinary$/^positive_case$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-restruct/restruct)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/go-restruct/restruct)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/stretchr/testify)

%description
This package provides the Go library source for github.com/anchore/go-macholibre.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
