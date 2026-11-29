# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bubbles
%define go_import_path  charm.land/bubbles/v2

Name:           go-charm-bubbles-v2
Version:        2.2.2
Release:        %autorelease
Summary:        TUI components for Bubble Tea applications (v2)
License:        MIT
URL:            https://github.com/charmbracelet/bubbles
#!RemoteAsset:  sha256:bcc3670167bbb0744ee773907e35e67a36bc05445ed2309d63585ac5c14a5130
Source0:        https://github.com/charmbracelet/bubbles/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/bubbletea/v2)
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/MakeNowJust/heredoc)
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/charmbracelet/harmonica)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/rivo/uniseg) >= 0.4.7+git20261110
BuildRequires:  go(github.com/sahilm/fuzzy)

Provides:       go(charm.land/bubbles/v2) = %{version}

Requires:       go(charm.land/bubbletea/v2)
Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/charmbracelet/harmonica)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/rivo/uniseg) >= 0.4.7+git20261110
Requires:       go(github.com/sahilm/fuzzy)

%description
Bubbles v2 provides reusable TUI components such as spinners, text inputs,
viewports, tables, paginators, and file pickers for Bubble Tea v2 applications.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
