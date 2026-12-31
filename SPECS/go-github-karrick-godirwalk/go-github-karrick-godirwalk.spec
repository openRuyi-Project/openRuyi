# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           godirwalk
%define go_import_path  github.com/karrick/godirwalk
# Example binaries import unpackaged github.com/karrick/golf or fail Go 1.27 vet.
%define go_test_exclude %{shrink:
    %{go_import_path}/examples/find-fast
    %{go_import_path}/examples/scanner
}

Name:           go-github-karrick-godirwalk
Version:        1.17.0
Release:        %autorelease
Summary:        Fast directory traversal library for Go
License:        BSD-2-Clause
URL:            https://github.com/karrick/godirwalk
#!RemoteAsset:  sha256:48606481cd2b60f4deb3a2c5e5d78289e833af6f43da4563a9cf5901c4ead6e2
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/karrick/godirwalk) = %{version}

%description
godirwalk provides a fast, low-allocation directory tree traversal API for Go
with configurable sorting, error callbacks, and symbolic link handling.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
