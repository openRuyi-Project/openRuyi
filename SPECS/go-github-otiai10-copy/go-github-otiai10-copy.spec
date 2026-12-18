# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           copy
%define go_import_path  github.com/otiai10/copy

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-otiai10-copy
Version:        1.14.1
Release:        %autorelease
Summary:        Copy copies directories recursively
License:        MIT
URL:            https://github.com/otiai10/copy
#!RemoteAsset:  sha256:32f7cd5dc0c182c4e5b86afe9e39bd6e9c1348f60de9c8511ff84ac1fcc295d8
Source0:        https://github.com/otiai10/copy/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/otiai10/mint)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/otiai10/copy) = %{version}

Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)

%description
Go library for recursively copying files and directories.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
