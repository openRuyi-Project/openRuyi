# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tcell
%define go_import_path  github.com/derailed/tcell/v2
%define tag_ver         2.3.1-rc.4

Name:           go-github-derailed-tcell-v2
Version:        2.3.1~rc.4
Release:        %autorelease
Summary:        Cell-based terminal UI library fork used by derailed/k9s
License:        Apache-2.0
URL:            https://github.com/derailed/tcell
#!RemoteAsset:  sha256:71c592fab8ee2cbe7a38372bdb41025cefd1c016d0bb4cf56d9c42036b99a03c
Source0:        %{url}/archive/refs/tags/v%{tag_ver}.tar.gz#/%{_name}-%{tag_ver}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gdamore/encoding)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/rs/zerolog)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)

Provides:       go(github.com/derailed/tcell/v2) = %{version}

Requires:       go(github.com/gdamore/encoding)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)

%description
derailed/tcell is a cell-based terminal handling package maintained for k9s
and derailed/tview.

%prep -a
# Example programs under _demos are not part of the importable library.
rm -rf _demos

%files
%doc AUTHORS CHANGESv2.adoc README.adoc
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
