# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mango-pflag
%define go_import_path  github.com/muesli/mango-pflag

Name:           go-github-muesli-mango-pflag
Version:        0.1.0
Release:        %autorelease
Summary:        pflag adapter for mango man-page generation
License:        MIT
URL:            https://github.com/muesli/mango-pflag
#!RemoteAsset:  sha256:401388ad1f0e75c26b748884362f29866f8e5f796a2f7dd2bb0793ac4067458d
Source0:        https://github.com/muesli/mango-pflag/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/muesli/mango)
BuildRequires:  go(github.com/muesli/roff)
BuildRequires:  go(github.com/spf13/pflag)

Provides:       go(github.com/muesli/mango-pflag) = %{version}

Requires:       go(github.com/muesli/mango)
Requires:       go(github.com/muesli/roff)
Requires:       go(github.com/spf13/pflag)

%description
mango-pflag connects spf13/pflag command flags with mango to produce UNIX
manual pages.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
