# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mango
%define go_import_path  github.com/muesli/mango

Name:           go-github-muesli-mango
Version:        0.2.0
Release:        %autorelease
Summary:        Man-page generator for Go CLI flag libraries
License:        MIT
URL:            https://github.com/muesli/mango
#!RemoteAsset:  sha256:51e658392534433189e6b853a4002f92dc784e6cbcb14ec2d7d6ac2a86abab2c
Source0:        https://github.com/muesli/mango/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/muesli/roff)

Provides:       go(github.com/muesli/mango) = %{version}

Requires:       go(github.com/muesli/roff)

%description
mango generates UNIX manual pages from Go CLI definitions and roff documents.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
