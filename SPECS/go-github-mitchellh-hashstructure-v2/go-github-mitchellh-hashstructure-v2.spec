# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           hashstructure
%define go_import_path  github.com/mitchellh/hashstructure/v2

Name:           go-github-mitchellh-hashstructure-v2
Version:        2.0.2
Release:        %autorelease
Summary:        Generate unique hash values for arbitrary Go data structures (v2)
License:        MIT
URL:            https://github.com/mitchellh/hashstructure
#!RemoteAsset:  sha256:3c6781f06d145547a3f08e365ee43c8c47b24d89baf1bc61bc971910f7fe4bbc
Source0:        https://github.com/mitchellh/hashstructure/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/mitchellh/hashstructure/v2) = %{version}

%description
hashstructure v2 creates stable 64-bit hash values for arbitrary Go structs,
slices, and maps for deduplication and caching.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
