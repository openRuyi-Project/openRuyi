# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           ultraviolet
%define go_import_path  github.com/charmbracelet/ultraviolet
%define commit_id       6b8d4baf91b4c933e6613b0eefc8f180f6eda002
# Conformance oracle tests require the unshipped go.mitchellh.com/libghostty package.
%define go_test_exclude %{go_import_path}/internal/conformance

Name:           go-github-charmbracelet-ultraviolet
Version:        0+git20261128.6b8d4ba
Release:        %autorelease
Summary:        Primitives for building terminal user interfaces in Go
License:        MIT
URL:            https://github.com/charmbracelet/ultraviolet
#!RemoteAsset:  sha256:75e4109504bd3e265e6a220eead7714f6be2ba0196d7fdea3b3903f91ef907bd
Source0:        https://github.com/charmbracelet/ultraviolet/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/charmbracelet/x)
BuildRequires:  go(github.com/clipperhouse/uax29/v2)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/muesli/cancelreader)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/xo/terminfo)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/charmbracelet/ultraviolet) = %{version}

Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/charmbracelet/x)
Requires:       go(github.com/clipperhouse/uax29/v2)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/muesli/cancelreader)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/xo/terminfo)
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)

%description
Ultraviolet provides cell-based rendering, terminal input handling, a diffing
renderer, and constraint-based layout primitives for building terminal user
interfaces in Go.

%prep -a
# examples/ imports lipgloss/v2 (circular) and charmbracelet/x/mosaic (unshipped
# x/image/draw); remove non-library example programs before testing and install.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
