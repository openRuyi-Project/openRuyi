# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           bubbly
%define go_import_path  github.com/anchore/bubbly
%define commit_id       8a411f9d8cbf91c3daeb146639b8ca17925782a6

Name:           go-github-anchore-bubbly
Version:        0+git20250717.8a411f9
Release:        %autorelease
Summary:        Go library for github.com/anchore/bubbly
License:        Apache-2.0
URL:            https://github.com/anchore/bubbly
#!RemoteAsset:  sha256:d8de0cb0644bf0a041e8b0a111d53124eb346efcd7a5650f52513ca829d1f407
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildOption(prep):  -n bubbly-%{commit_id}
# Update taskprogress right-aligned context snapshots for newer lipgloss preserving trailing space.
Patch0:         0001-tests-update-taskprogress-snapshots-for-lipgloss.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/acarl005/stripansi)
BuildRequires:  go(github.com/charmbracelet/bubbles)
BuildRequires:  go(github.com/charmbracelet/bubbletea)
BuildRequires:  go(github.com/charmbracelet/lipgloss)
BuildRequires:  go(github.com/erikgeiser/promptkit)
BuildRequires:  go(github.com/gkampitakis/go-snaps)
BuildRequires:  go(github.com/scylladb/go-set)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/wagoodman/go-partybus)
BuildRequires:  go(github.com/wagoodman/go-progress)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/acarl005/stripansi)
Requires:       go(github.com/charmbracelet/bubbles)
Requires:       go(github.com/charmbracelet/bubbletea)
Requires:       go(github.com/charmbracelet/lipgloss)
Requires:       go(github.com/erikgeiser/promptkit)
Requires:       go(github.com/gkampitakis/go-snaps)
Requires:       go(github.com/scylladb/go-set)
Requires:       go(github.com/stretchr/testify)
Requires:       go(github.com/wagoodman/go-partybus)
Requires:       go(github.com/wagoodman/go-progress)

%description
This package provides the Go library source for github.com/anchore/bubbly.

%prep -a
# Adapt taskprogress tests to openRuyi's newer go-progress where Manual fields use methods.
sed -i \
    -e '/N:[[:space:]]*40,/,/[[:space:]]*}/d' \
    -e 's/prog := &progress\.Manual{/prog := progress.NewManual(-1); prog.Set(40)/' \
    -e 's/prog\.N, prog\.Total = \([^,]*\), \(.*\)/prog.Set(\1); prog.SetTotal(\2)/' \
    -e 's/prog\.Err = \(.*\)/prog.SetError(\1)/' \
    bubbles/taskprogress/model_test.go

%files
%doc CONTRIBUTING.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
