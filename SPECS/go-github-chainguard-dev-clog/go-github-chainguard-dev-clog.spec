# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           clog
%define go_import_path  github.com/chainguard-dev/clog

Name:           go-github-chainguard-dev-clog
Version:        1.8.1
Release:        %autorelease
Summary:        Contextual log/slog helpers for Go
License:        Apache-2.0
URL:            https://github.com/chainguard-dev/clog
#!RemoteAsset:  sha256:f3b9d2ba50cd740bb3535c7a02f6416cc20958349d18d75b39700455b94be7c2
Source0:        https://github.com/chainguard-dev/clog/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
github.com/chainguard-dev/clog provides context-aware wrappers and GCP trace
helpers built on Go's standard library log/slog package.

%prep -a
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
