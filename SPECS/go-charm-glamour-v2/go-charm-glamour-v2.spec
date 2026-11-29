# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           glamour
%define go_import_path  charm.land/glamour/v2
%define commit_id       010543cac1a07c9bfd9969e58d683f2ddef4c8f7

Name:           go-charm-glamour-v2
Version:        2.0.1+git20261128.010543c
Release:        %autorelease
Summary:        Stylesheet-based Markdown rendering for ANSI terminals (v2)
License:        MIT
URL:            https://github.com/charmbracelet/glamour
#!RemoteAsset:  sha256:aae6d3e6c7984424fb43834d1341b56d1dfeae39c7dd2725dd5db964823ea791
Source0:        https://github.com/charmbracelet/glamour/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/alecthomas/chroma/v2)
BuildRequires:  go(github.com/aymanbagabas/go-udiff)
BuildRequires:  go(github.com/aymerick/douceur)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/dlclark/regexp2)
BuildRequires:  go(github.com/gorilla/css)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/mattn/go-isatty)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/microcosm-cc/bluemonday)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/xo/terminfo)
BuildRequires:  go(github.com/yuin/goldmark)
BuildRequires:  go(github.com/yuin/goldmark-emoji)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)

Provides:       go(charm.land/glamour/v2) = %{version}

Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/alecthomas/chroma/v2)
Requires:       go(github.com/aymerick/douceur)
Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/dlclark/regexp2)
Requires:       go(github.com/gorilla/css)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/mattn/go-isatty)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/microcosm-cc/bluemonday)
Requires:       go(github.com/muesli/reflow)
Requires:       go(github.com/muesli/termenv)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/xo/terminfo)
Requires:       go(github.com/yuin/goldmark)
Requires:       go(github.com/yuin/goldmark-emoji)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/text)

%description
Glamour v2 renders Markdown documents and templates to ANSI-styled terminal
output using built-in or customizable stylesheets.

%prep -a
# Remove standalone demo module under examples/.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
