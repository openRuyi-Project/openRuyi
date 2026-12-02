# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           perf-heatmap
%define go_import_path  github.com/quasilyte/perf-heatmap
%define commit_id       7361377975b80a6f1463c0b7e0982cccd5da6b89

Name:           go-github-quasilyte-perf-heatmap
Version:        0+git20261202.7361377975b8
Release:        %autorelease
Summary:        Heatmap indexes for Go profiling data
License:        MIT
URL:            https://github.com/quasilyte/perf-heatmap
#!RemoteAsset:  sha256:ba4c97f0bb8474ef479dcb157ca1e9db62305d3460ac048aa6202ef4f2f2c60d
Source0:        https://github.com/quasilyte/perf-heatmap/archive/%{commit_id}.tar.gz#/%{_name}-%{commit_id}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cespare/subcmd)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/pprof)

Provides:       go(github.com/quasilyte/perf-heatmap) = %{version}

Requires:       go(github.com/cespare/subcmd)
Requires:       go(github.com/google/pprof)

%description
perf-heatmap builds heatmap indexes from pprof profiles for use by Go
analysis tools. This package includes the library and diagnostic command
sources.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
