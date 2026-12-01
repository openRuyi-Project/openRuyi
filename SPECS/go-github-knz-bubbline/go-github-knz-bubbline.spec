# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bubbline
%define go_import_path  github.com/knz/bubbline
%define commit_id       486954f9953fc425599f4064626f73ce42ca31bb

Name:           go-github-knz-bubbline
Version:        0+git20261201.486954f
Release:        %autorelease
Summary:        Terminal line editing for Go
License:        Apache-2.0 AND MIT
URL:            https://github.com/knz/bubbline
#!RemoteAsset:  sha256:6e907f52f3e52280c2f90511d656e9395d2c53541b88d8d20f76f5dce85d6593
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
# The bundled textarea implementation is derived from Bubbles (MIT).
#!RemoteAsset:  sha256:72e5acf0aebc08dd352fcc422e209d08208202b02cfd49cbdd30db55c24940b8
Source1:        https://github.com/charmbracelet/bubbles/raw/a6a12c4a31ebfa225a55e5f7c0fff1c09060bb28/LICENSE#/LICENSE.bubbles
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep the public search styles with the current textinput API.
Patch2000:      2000-adapt-current-textinput-styles.patch
# Preserve cursor-position assertions on workers without a terminal.
Patch2001:      2001-render-test-cursors-with-explicit-ansi-profile.patch

# Prevent a second wrap from hiding the cursor when MaxWidth is set.
Patch2002:      2002-reserve-prompt-width-inside-viewport.patch
# Match current widget output while retaining cursor and editing assertions.
Patch2003:      2003-refresh-widget-rendering-fixtures.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/atotto/clipboard)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/cockroachdb/datadriven)
BuildRequires:  go(github.com/knz/catwalk)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/muesli/reflow)
BuildRequires:  go(github.com/muesli/termenv)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/atotto/clipboard)
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/muesli/reflow)
Requires:       go(golang.org/x/sys/unix)

%description
Bubbline provides multiline input editing, history and completion
for terminal applications built with Bubble Tea.

%prep -a
cp %{SOURCE1} LICENSE.bubbles
# Upstream examples and demonstration commands are separate from the library.
rm -rf examples

%files
%doc README.md
%license LICENSE LICENSE.bubbles
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
