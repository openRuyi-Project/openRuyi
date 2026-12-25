# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           try
%define go_import_path  github.com/dsnet/try

Name:           go-github-dsnet-try
Version:        0.0.3
Release:        %autorelease
Summary:        Generic error-handling helpers for Go
License:        BSD-3-Clause
URL:            https://github.com/dsnet/try
#!RemoteAsset:  sha256:571ce905b7589ae8cc8d4dd2786bdedccd2e71c86d49e05a63498e0f0ef5780d
Source0:        https://github.com/dsnet/try/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep exact frame assertions independent of the source checkout path.
Patch2000:      2000-use-absolute-stack-frame-fixture-paths.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/dsnet/try) = %{version}

%description
Try provides generic helpers for propagating errors through deferred
handlers, inspired by the Go try proposal.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
