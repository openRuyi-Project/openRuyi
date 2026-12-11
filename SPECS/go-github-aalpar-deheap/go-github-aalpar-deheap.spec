# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           deheap
%define go_import_path  github.com/aalpar/deheap

Name:           go-github-aalpar-deheap
Version:        1.1.2
Release:        %autorelease
Summary:        Double-ended priority heap for Go
License:        MIT
URL:            https://github.com/aalpar/deheap
#!RemoteAsset:  sha256:2cdda2bdbed4fd48ec0428fd29e84622c439be26f70999a336479fbfac15ad0e
Source0:        https://github.com/aalpar/deheap/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Deheap implements a min-max heap with logarithmic insertion and removal
of both the smallest and largest elements.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
