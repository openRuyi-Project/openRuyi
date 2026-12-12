# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           admission
%define go_import_path  github.com/zeebo/admission/v3

Name:           go-github-zeebo-admission-v3
Version:        3.0.3
Release:        %autorelease
Summary:        Admission control structures for Go
License:        Apache-2.0
URL:            https://github.com/zeebo/admission
#!RemoteAsset:  sha256:8f66ca24c04ca0b9e6e73b6ea89524c8e50f39714450ab59131ef7aa079069de
Source0:        https://github.com/zeebo/admission/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/spacemonkeygo/monkit/v3)
BuildRequires:  go(github.com/zeebo/assert)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(github.com/zeebo/float16)
BuildRequires:  go(github.com/zeebo/incenc)

Provides:       go(%{go_import_path}) = %{version}

%description
This library provides admission control data structures for deciding
which items to retain in bounded caches.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
