# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mango-kong
%define go_import_path  github.com/alecthomas/mango-kong

Name:           go-github-alecthomas-mango-kong
Version:        0.1.0
Release:        %autorelease
Summary:        Kong adapter for mango man-page generation
License:        MIT
URL:            https://github.com/alecthomas/mango-kong
#!RemoteAsset:  sha256:7adca7bfc2dbe8cfb7b4d8d64614cd4253e1e75751eff5540e417c7ca0486321
Source0:        https://github.com/alecthomas/mango-kong/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/alecthomas/kong)
BuildRequires:  go(github.com/muesli/mango)
BuildRequires:  go(github.com/muesli/roff)

Provides:       go(github.com/alecthomas/mango-kong) = %{version}

Requires:       go(github.com/alecthomas/kong)
Requires:       go(github.com/muesli/mango)
Requires:       go(github.com/muesli/roff)

%description
mango-kong integrates alecthomas/kong command structs with mango to generate
UNIX manual pages.

%files
%doc README.md
%license COPYING
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
