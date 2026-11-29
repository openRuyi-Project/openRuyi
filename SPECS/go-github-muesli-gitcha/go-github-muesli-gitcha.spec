# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gitcha
%define go_import_path  github.com/muesli/gitcha

Name:           go-github-muesli-gitcha
Version:        0.3.0
Release:        %autorelease
Summary:        Go helpers to discover and inspect git repositories
License:        MIT
URL:            https://github.com/muesli/gitcha
#!RemoteAsset:  sha256:6d86f5de3965b5533fe91ec1529b48f4fb3ff55625a6e04ad11d1c1379e3bdef
Source0:        https://github.com/muesli/gitcha/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestGitRepoForPath expects the extracted release archive to be a git checkout.
BuildOption(check):  -skip '^TestGitRepoForPath$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/sabhiram/go-gitignore)

Provides:       go(github.com/muesli/gitcha) = %{version}

Requires:       go(github.com/sabhiram/go-gitignore)

%description
gitcha provides helper utilities for traversing directories and discovering git
repository metadata while respecting gitignore rules.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
