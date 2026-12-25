# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           incenc
%define go_import_path  github.com/zeebo/incenc
%define commit_id       0d92902eec542dda12cf62dfbcdd8397d3c821f5

Name:           go-github-zeebo-incenc
Version:        0+git20261212.0d92902
Release:        %autorelease
Summary:        Incremental integer encoding for Go
License:        Apache-2.0
URL:            https://github.com/zeebo/incenc
#!RemoteAsset:  sha256:558e993f21f70fb4fd9186cefa09ba3467ad54dcb6f356f1d53cc1b9b82109f0
Source0:        https://github.com/zeebo/incenc/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/zeebo/errs)

Requires:       go(github.com/zeebo/errs)

Provides:       go(%{go_import_path}) = %{version}

%description
Incenc provides compact incremental integer encoding and decoding
for ordered numeric sequences.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
