# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           lipgloss
%define go_import_path  charm.land/lipgloss/v2

Name:           go-charm-lipgloss-v2
Version:        2.1.1
Release:        %autorelease
Summary:        Style definitions for nice terminal layouts (v2)
License:        MIT
URL:            https://github.com/charmbracelet/lipgloss
#!RemoteAsset:  sha256:8f59d1613c97aeec275b4c2f520c5147037701f8c8e5e22edafba237950e977e
Source0:        https://github.com/charmbracelet/lipgloss/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/aymanbagabas/go-udiff)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/ultraviolet)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/clipperhouse/displaywidth)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/rivo/uniseg)

Provides:       go(charm.land/lipgloss/v2) = %{version}

Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/ultraviolet)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/clipperhouse/displaywidth)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/rivo/uniseg)

%description
Lip Gloss v2 provides expressive, declarative style definitions, colors,
borders, tables, trees, and layout utilities for terminal applications in Go.

%prep -a
# Remove demo programs that create circular dependencies on bubbletea/v2 and wish/v2.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
