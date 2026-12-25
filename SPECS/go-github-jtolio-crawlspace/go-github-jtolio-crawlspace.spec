# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           crawlspace
%define go_import_path  github.com/jtolio/crawlspace
%define commit_id       69abbbe5a93fc27c32b1df6c4f9f0464c56e1045

Name:           go-github-jtolio-crawlspace
Version:        0+git20261212.69abbbe
Release:        %autorelease
Summary:        Runtime object inspection for Go
License:        Apache-2.0
URL:            https://github.com/jtolio/crawlspace
#!RemoteAsset:  sha256:504e7780e8bb182a4b3853a32d4aefaf107646de64b694f1bdc31d3e4c4972b8
Source0:        https://github.com/jtolio/crawlspace/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/kr/pretty)
BuildRequires:  go(github.com/zeebo/goof)
BuildRequires:  go(github.com/zeebo/sudo)

Provides:       go(%{go_import_path}) = %{version}

%description
Crawlspace exposes registered Go objects to a small reflection-based
scripting language for inspecting a running process.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
