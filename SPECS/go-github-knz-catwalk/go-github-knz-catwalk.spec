# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           catwalk
%define go_import_path  github.com/knz/catwalk

Name:           go-github-knz-catwalk
Version:        0.1.4
Release:        %autorelease
Summary:        Testing helpers for Bubble Tea applications
License:        Apache-2.0
URL:            https://github.com/knz/catwalk
#!RemoteAsset:  sha256:cb8d5e9bcd3944ed1368c77d4515903953f0990390c840a5ed77496b4af177ff
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Preserve the quoted-character fixtures under current Go vet.
Patch2000:      2000-format-observed-value-as-rune.patch
# Match current Bubbles layout and Bubble Tea message representations.
Patch2001:      2001-refresh-current-bubble-tea-fixtures.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/cockroachdb/datadriven)
BuildRequires:  go(github.com/knz/lipgloss-convert)
BuildRequires:  go(github.com/kr/pretty)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/cockroachdb/datadriven)
Requires:       go(github.com/knz/lipgloss-convert)
Requires:       go(github.com/kr/pretty)

%description
Catwalk drives Bubble Tea models with scripted input and checks their output.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf example

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
