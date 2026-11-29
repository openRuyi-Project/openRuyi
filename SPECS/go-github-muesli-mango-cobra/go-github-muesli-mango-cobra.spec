# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           mango-cobra
%define go_import_path  github.com/muesli/mango-cobra

Name:           go-github-muesli-mango-cobra
Version:        1.3.0
Release:        %autorelease
Summary:        Cobra adapter for mango man-page generation
License:        MIT
URL:            https://github.com/muesli/mango-cobra
#!RemoteAsset:  sha256:14ac9bf4cf3be5cf6cd66f3b0ddc5d25281eb5c55d6d43e4b5751b4ed5883c14
Source0:        https://github.com/muesli/mango-cobra/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/muesli/mango)
BuildRequires:  go(github.com/muesli/mango-pflag)
BuildRequires:  go(github.com/muesli/roff)
BuildRequires:  go(github.com/spf13/cobra)

Provides:       go(github.com/muesli/mango-cobra) = %{version}

Requires:       go(github.com/muesli/mango)
Requires:       go(github.com/muesli/mango-pflag)
Requires:       go(github.com/muesli/roff)
Requires:       go(github.com/spf13/cobra)

%description
mango-cobra connects spf13/cobra commands and subcommands with mango to
generate UNIX manual pages.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
