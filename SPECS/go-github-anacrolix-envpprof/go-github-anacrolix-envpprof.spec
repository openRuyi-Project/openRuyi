# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           envpprof
%define go_import_path  github.com/anacrolix/envpprof

Name:           go-github-anacrolix-envpprof
Version:        1.0.0
Release:        %autorelease
Summary:        Environment-configured profiling for Go
License:        MIT
URL:            https://github.com/anacrolix/envpprof
#!RemoteAsset:  sha256:329f539f579db58d45cbc89fbd33f16d3199d317d4de4677b162804690f22b0d
Source0:        https://github.com/anacrolix/envpprof/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Envpprof enables runtime profiling for Go programs through environment
variables and exposes standard pprof diagnostics.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
