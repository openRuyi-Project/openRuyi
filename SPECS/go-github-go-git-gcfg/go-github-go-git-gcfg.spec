# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gcfg
%define go_import_path  github.com/go-git/gcfg
%define commit_id       3a3c6141e376c06bf6ca92f0450e974250b4367a

Name:           go-github-go-git-gcfg
Version:        0+git20261202.3a3c6141e376
Release:        %autorelease
Summary:        Git-style configuration parser for Go
License:        BSD-3-Clause
URL:            https://github.com/go-git/gcfg
#!RemoteAsset:  sha256:161f647ab7d9869ffc227baaad07e9cc2cd7bc1db192a26a3de5efebfd0344e4
Source0:        https://github.com/go-git/gcfg/archive/%{commit_id}.tar.gz#/%{_name}-%{commit_id}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# The v1 snapshot fails TestReadStringInto on Git line continuations.
# Backport the fix without changing the module path to /v2.
# https://github.com/go-git/gcfg/commit/29f7ed26a983eaad126debe23adb5cdf1a6bb777
Patch1000:      1000-backport-git-line-continuations.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(gopkg.in/warnings.v0)

Requires:       go(gopkg.in/warnings.v0)

%description
gcfg reads Git-style configuration files into Go structs and supports
sections, subsections, user-defined types, and multiline values.

%files
%doc README
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
