# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goskiplist
%define go_import_path  github.com/ryszard/goskiplist
%define commit_id       2dfbae5fcf46374f166f8969cb07e167f1be6273

Name:           go-github-ryszard-goskiplist
Version:        0+git20261212.2dfbae5
Release:        %autorelease
Summary:        Skip list data structures for Go
License:        Apache-2.0
URL:            https://github.com/ryszard/goskiplist
#!RemoteAsset:  sha256:bbb79452c13da81f5299da3e127509e5e2ef86b7223d32e061927b256e5ae788
Source0:        https://github.com/ryszard/goskiplist/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Goskiplist implements ordered maps and sets using probabilistically
balanced skip lists with efficient insertion, removal, and lookup.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
