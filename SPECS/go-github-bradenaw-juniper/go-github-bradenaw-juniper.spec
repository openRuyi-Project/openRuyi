# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           juniper
%define go_import_path  github.com/bradenaw/juniper

Name:           go-github-bradenaw-juniper
Version:        0.15.3
Release:        %autorelease
Summary:        Generic collections and concurrency utilities for Go
License:        MIT
URL:            https://github.com/bradenaw/juniper
#!RemoteAsset:  sha256:55a40c6dfdf1d7024dbb85bfcca189b3f688f1f277a16d6cb367b77dc8446dac
Source0:        https://github.com/bradenaw/juniper/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Log test diagnostics literally and retain the current Go vet checks.
Patch2000:      2000-log-tree-dumps-literally.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sync/errgroup)

Provides:       go(%{go_import_path}) = %{version}

%description
Juniper provides generic containers, iterators, collection algorithms,
and concurrency utilities for Go applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
