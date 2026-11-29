# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bubbletea
%define go_import_path  charm.land/bubbletea/v2

Name:           go-charm-bubbletea-v2
Version:        2.1.2
Release:        %autorelease
Summary:        Framework for building terminal user interfaces using The Elm Architecture (v2)
License:        MIT
URL:            https://github.com/charmbracelet/bubbletea
#!RemoteAsset:  sha256:6d4d94e245d9217c3b7df9f041a59975f91f425f2a867409e9cffd1a7f8652f7
Source0:        https://github.com/charmbracelet/bubbletea/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/ultraviolet)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/muesli/cancelreader)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(charm.land/bubbletea/v2) = %{version}

Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/ultraviolet)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/muesli/cancelreader)
Requires:       go(golang.org/x/sys)

%description
Bubble Tea v2 is a Go terminal UI framework based on The Elm Architecture,
featuring a cell-based renderer, keyboard and mouse input handling, and built-in
color downsampling.

%prep -a
# Remove demo and tutorial programs that depend on downstream lipgloss/v2, bubbles/v2, and glamour/v2.
rm -rf examples tutorials

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
