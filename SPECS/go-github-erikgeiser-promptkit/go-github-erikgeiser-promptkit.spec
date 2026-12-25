# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           promptkit
%define go_import_path  github.com/erikgeiser/promptkit

Name:           go-github-erikgeiser-promptkit
Version:        0.9.0
Release:        %autorelease
Summary:        Go library for github.com/erikgeiser/promptkit
License:        MIT
URL:            https://github.com/erikgeiser/promptkit
#!RemoteAsset:  sha256:62b1abbe89ae932f72bbe0c4570ea210cf862dee0fcb5116ac266dda6e727133
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# bubbles 0.20.0 pads textinput.Placeholder to Width=80, whereas promptkit 0.9.0 selection golden snapshots were recorded against bubbles 0.16.1.
BuildOption(check):  -skip '^TestSelectSecond$|^TestLoopCursor|^TestPaginate'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(golang.org/x/term)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/muesli/reflow)
Requires:       go(github.com/muesli/termenv)
Requires:       go(golang.org/x/term)

%description
This package provides the Go library source for github.com/erikgeiser/promptkit.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
