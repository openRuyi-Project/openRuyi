# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           formats
%define go_import_path  github.com/transparency-dev/formats

Name:           go-github-transparency-dev-formats
Version:        0.1.1
Release:        %autorelease
Summary:        Checkpoint and note formats for transparency logs in Go
License:        Apache-2.0
URL:            https://github.com/transparency-dev/formats
#!RemoteAsset:  sha256:605b4773c1b29a2884b7baa4c9b39d0bb9b9df6e5395adb3bca09379e6e78ef3
Source0:        https://github.com/transparency-dev/formats/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(filippo.io/mldsa)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/mod)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(filippo.io/mldsa)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/mod)

%description
github.com/transparency-dev/formats provides reusable signed note and log
checkpoint parsing and verification implementations for transparent logs.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
