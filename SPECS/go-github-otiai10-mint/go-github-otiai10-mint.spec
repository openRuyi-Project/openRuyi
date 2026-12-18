# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mint
%define go_import_path  github.com/otiai10/mint

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-otiai10-mint
Version:        1.6.3
Release:        %autorelease
Summary:        The very minimum assertion for Go
License:        MIT
URL:            https://github.com/otiai10/mint
#!RemoteAsset:  sha256:b02c8a525922a7eb63f03ef8a3223f4a167d7454b7c3df722f1901fadbe07b5b
Source0:        https://github.com/otiai10/mint/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/otiai10/mint) = %{version}

%description
Lightweight testing and assertion helper library for Go.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
