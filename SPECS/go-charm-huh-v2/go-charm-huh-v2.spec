# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           huh
%define go_import_path  charm.land/huh/v2

Name:           go-charm-huh-v2
Version:        2.0.3
Release:        %autorelease
Summary:        Terminal-based interactive forms and prompts library for Go (v2)
License:        MIT
URL:            https://github.com/charmbracelet/huh
#!RemoteAsset:  sha256:10582b57a16f5300f5a9b3f6b217cb60e3397ba223b5078a31171d81eb1fc098
Source0:        https://github.com/charmbracelet/huh/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/bubbles/v2)
BuildRequires:  go(charm.land/bubbletea/v2)
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/catppuccin/go)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/mitchellh/hashstructure/v2)

Provides:       go(charm.land/huh/v2) = %{version}

Requires:       go(charm.land/bubbles/v2)
Requires:       go(charm.land/bubbletea/v2)
Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/catppuccin/go)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/mitchellh/hashstructure/v2)

%description
Huh v2 is a Go library for building interactive terminal forms, selects,
confirmations, and accessible prompts integrated with Bubble Tea v2.

%prep -a
# Remove demo programs that import downstream wish/v2 and ssh modules.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
