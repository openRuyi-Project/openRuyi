# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           pool
%define go_import_path  github.com/thales-e-security/pool

Name:           go-github-thales-e-security-pool
Version:        0.0.2
Release:        %autorelease
Summary:        Resource pool for Go
License:        Apache-2.0
URL:            https://github.com/thales-e-security/pool
#!RemoteAsset:  sha256:b7fcf4c1fa0c5a2f4bdf1851e9ee38d1d9823b9faa48a8ace721ab615b088348
Source0:        https://github.com/thales-e-security/pool/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library manages reusable resources with bounded capacity,
allocation callbacks, and idle resource cleanup.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
