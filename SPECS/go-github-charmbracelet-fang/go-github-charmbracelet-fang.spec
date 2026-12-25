# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fang
%define go_import_path  github.com/charmbracelet/fang

Name:           go-github-charmbracelet-fang
Version:        1.0.0
Release:        %autorelease
Summary:        Command-line application helpers for Cobra
License:        MIT
URL:            https://github.com/charmbracelet/fang
#!RemoteAsset:  sha256:fa9c1ac68e08fdd6be2c3b0379175ec090fe7a139e48162384e79d4039f90d31
Source0:        https://github.com/charmbracelet/fang/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/x/ansi)
BuildRequires:  go(github.com/charmbracelet/x/exp/charmtone)
BuildRequires:  go(github.com/charmbracelet/x/exp/golden)
BuildRequires:  go(github.com/charmbracelet/x/term)
BuildRequires:  go(github.com/muesli/mango-cobra)
BuildRequires:  go(github.com/muesli/roff)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/text)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/x/ansi)
Requires:       go(github.com/charmbracelet/x/exp/charmtone)
Requires:       go(github.com/charmbracelet/x/term)
Requires:       go(github.com/muesli/mango-cobra)
Requires:       go(github.com/muesli/roff)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(golang.org/x/text)

%description
Fang adds styled help, error handling and command execution helpers
to Cobra applications.

%files
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
