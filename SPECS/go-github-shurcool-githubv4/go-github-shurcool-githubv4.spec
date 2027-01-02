# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           githubv4
%define go_import_path  github.com/shurcooL/githubv4
%define commit_id       48295856cce734663ddbd790ff54800f784f3193

Name:           go-github-shurcool-githubv4
Version:        0+git20261128.4829585
Release:        %autorelease
Summary:        Client library for the GitHub GraphQL API v4
License:        MIT
URL:            https://github.com/shurcooL/githubv4
#!RemoteAsset:  sha256:c168555e6535ec87ec02ae5490d74060c242c0cfcd423b8713776b3018149a8f
Source0:        https://github.com/shurcooL/githubv4/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/shurcooL/graphql)
BuildRequires:  go(golang.org/x/oauth2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/shurcooL/graphql)
Requires:       go(golang.org/x/oauth2)

%description
Package githubv4 is a client library for accessing the GitHub GraphQL API v4.

%prep -a
# Remove demo binary under example/.
rm -rf example

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
