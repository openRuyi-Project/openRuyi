# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mds
%define go_import_path  github.com/creachadair/mds

Name:           go-github-creachadair-mds
Version:        0.31.0
Release:        %autorelease
Summary:        Generic data structures for Go
License:        BSD-3-Clause
URL:            https://github.com/creachadair/mds
#!RemoteAsset:  sha256:f6960fcccc18daa04eba39fc1d35a243787c69d69c922bee27b60c5b42fc7342
Source0:        https://github.com/creachadair/mds/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/creachadair/msync)
BuildRequires:  go(github.com/google/go-cmp)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/creachadair/msync)
Requires:       go(github.com/google/go-cmp)

%description
MDS provides generic maps, sets, queues, trees and value utilities for Go.

%check -p
# GOPATH mode lacks the module's Go 1.24 default and selects the old HTTP mux.
# Keep the Go 1.22+ method-aware routing required by the HTTP helper tests.
export GODEBUG=httpmuxgo121=0

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
