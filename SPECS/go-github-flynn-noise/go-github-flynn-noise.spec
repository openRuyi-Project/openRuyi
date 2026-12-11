# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           noise
%define go_import_path  github.com/flynn/noise

Name:           go-github-flynn-noise
Version:        1.1.0
Release:        %autorelease
Summary:        Noise protocol framework for Go
License:        BSD-3-Clause
URL:            https://github.com/flynn/noise
#!RemoteAsset:  sha256:8acf011f762a85d19492c77139c464799235df22a6b53ca2bec27c7fb86f9aa4
Source0:        https://github.com/flynn/noise/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(gopkg.in/check.v1)

Provides:       go(%{go_import_path}) = %{version}

%description
This library implements the Noise protocol framework for building
authenticated and encrypted communication channels.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
