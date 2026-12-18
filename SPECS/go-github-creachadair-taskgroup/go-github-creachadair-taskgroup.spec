# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           taskgroup
%define go_import_path  github.com/creachadair/taskgroup

Name:           go-github-creachadair-taskgroup
Version:        0.14.4
Release:        %autorelease
Summary:        Concurrent task groups for Go
License:        BSD-3-Clause
URL:            https://github.com/creachadair/taskgroup
#!RemoteAsset:  sha256:40e3dea9ec38647003538ceb5ce6d70919c907f78aa4f90124fd20c8ce312e49
Source0:        https://github.com/creachadair/taskgroup/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Taskgroup coordinates concurrent tasks, propagates errors and manages
cancellation and concurrency limits.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
