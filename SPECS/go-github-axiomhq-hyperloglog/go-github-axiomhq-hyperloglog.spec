# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           hyperloglog
%define go_import_path  github.com/axiomhq/hyperloglog

Name:           go-github-axiomhq-hyperloglog
Version:        0.2.6
Release:        %autorelease
Summary:        HyperLogLog cardinality estimation for Go
License:        MIT
URL:            https://github.com/axiomhq/hyperloglog
#!RemoteAsset:  sha256:0067db5590416f821fbbacdaff4d95245a85694e3be4fb8aa88d492c33b520aa
Source0:        https://github.com/axiomhq/hyperloglog/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/dgryski/go-metro)
BuildRequires:  go(github.com/kamstrup/intmap)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/dgryski/go-metro)
Requires:       go(github.com/kamstrup/intmap)

%description
This package implements HyperLogLog cardinality estimation with sparse
and dense representations and sketch merging.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
