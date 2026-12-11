# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tview
%define go_import_path  github.com/derailed/tview

Name:           go-github-derailed-tview
Version:        0.8.5
Release:        %autorelease
Summary:        Terminal UI widgets library fork used by derailed/k9s
License:        MIT
URL:            https://github.com/derailed/tview
#!RemoteAsset:  sha256:70af4390c1e827a323f88de13518705aa54027fbd52e074d7b5002999e08b9cc
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/derailed/tcell/v2)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/rivo/tview)
BuildRequires:  go(github.com/rivo/uniseg)

Provides:       go(github.com/derailed/tview) = %{version}

Requires:       go(github.com/derailed/tcell/v2)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/rivo/uniseg)

%description
derailed/tview provides rich interactive terminal UI components (tables, trees,
forms, and modals) for k9s.

%prep -a
# Demo applications are non-product examples and not part of the library.
rm -rf demos

%files
%doc CONTRIBUTING.md README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
