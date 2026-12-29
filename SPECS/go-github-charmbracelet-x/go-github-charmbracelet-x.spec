# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           x
%define go_import_path  github.com/charmbracelet/x
%define commit_id       ee8f5034ce23802737c556faec48cfcf1abb7456
# Assign real module versions to independently tagged submodules; the remaining
# nested modules in this snapshot inherit the package snapshot version.
%global go_submodules %{expand:
%{go_import_path}/ansi 0.11.10
%{go_import_path}/cellbuf 0.0.15
%{go_import_path}/colors %{version}
%{go_import_path}/conpty %{version}
%{go_import_path}/editor 0.2.0
%{go_import_path}/errors %{version}
%{go_import_path}/etag %{version}
%{go_import_path}/exp/charmtone %{version}
%{go_import_path}/exp/golden %{version}
%{go_import_path}/exp/higherorder %{version}
%{go_import_path}/exp/maps %{version}
%{go_import_path}/exp/open %{version}
%{go_import_path}/exp/ordered 0.1.0
%{go_import_path}/exp/slice %{version}
%{go_import_path}/exp/strings %{version}
%{go_import_path}/exp/teatest %{version}
%{go_import_path}/exp/teatest/v2 %{version}
%{go_import_path}/exp/toner %{version}
%{go_import_path}/gitignore %{version}
%{go_import_path}/input 0.3.7
%{go_import_path}/json %{version}
%{go_import_path}/mosaic %{version}
%{go_import_path}/nerdfont %{version}
%{go_import_path}/pony %{version}
%{go_import_path}/powernap %{version}
%{go_import_path}/sshkey %{version}
%{go_import_path}/term 0.2.2
%{go_import_path}/termios 0.1.1
%{go_import_path}/vcr %{version}
%{go_import_path}/vt %{version}
%{go_import_path}/vttest %{version}
%{go_import_path}/wcwidth %{version}
%{go_import_path}/windows 0.2.2
%{go_import_path}/xpty 0.1.3
}
# Exclude only subtrees with upward dependency cycles on higher-level Charm
# modules (lipgloss, bubbletea, huh, ultraviolet, fang).
%define go_test_exclude_glob %{shrink:
    %{go_import_path}/colors
    %{go_import_path}/examples*
    %{go_import_path}/exp/teatest*
    %{go_import_path}/pony*
    %{go_import_path}/sshkey
    %{go_import_path}/vt*
}

Name:           go-github-charmbracelet-x
Version:        0+git20261128.ee8f503
Release:        %autorelease
Summary:        Charm experimental packages
License:        MIT
URL:            https://github.com/charmbracelet/x
#!RemoteAsset:  sha256:9136ac359e5d4069b31ce4266c964894d5c6340f8c5738b590824b3fdf352073
Source0:        https://github.com/charmbracelet/x/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip mosaic/TestRender (GitHub archive stores fixtures/charm-wish.png as a Git LFS pointer)
# and powernap/TestLoadDefaults/clangd (upstream configs.json added c.doxygen/cpp.doxygen).
BuildOption(check):  -skip '^TestRender$|^TestLoadDefaults$/^clangd$'

BuildRequires:  go
BuildRequires:  go-rpm-macros >= 0.4
BuildRequires:  go(github.com/aymanbagabas/go-udiff)
BuildRequires:  go(github.com/bits-and-blooms/bitset)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/clipperhouse/displaywidth)
BuildRequires:  go(github.com/clipperhouse/uax29/v2)
BuildRequires:  go(github.com/creack/pty)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/lucasb-eyer/go-colorful)
BuildRequires:  go(github.com/mattn/go-runewidth)
BuildRequires:  go(github.com/mitchellh/mapstructure)
BuildRequires:  go(github.com/muesli/cancelreader)
BuildRequires:  go(github.com/rivo/uniseg)
BuildRequires:  go(github.com/sourcegraph/jsonrpc2)
BuildRequires:  go(github.com/xo/terminfo)
BuildRequires:  go(go.yaml.in/yaml/v4)
BuildRequires:  go(golang.org/x/image)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gopkg.in/dnaeon/go-vcr.v4)

Provides:       go(github.com/charmbracelet/x) = %{version}
Provides:       go(github.com/charmbracelet/x/powernap) = %{version}

Requires:       go(github.com/aymanbagabas/go-udiff)
Requires:       go(github.com/bits-and-blooms/bitset)
Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/clipperhouse/displaywidth)
Requires:       go(github.com/clipperhouse/uax29/v2)
Requires:       go(github.com/creack/pty)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/lucasb-eyer/go-colorful)
Requires:       go(github.com/mattn/go-runewidth)
Requires:       go(github.com/mitchellh/mapstructure)
Requires:       go(github.com/muesli/cancelreader)
Requires:       go(github.com/rivo/uniseg)
Requires:       go(github.com/sourcegraph/jsonrpc2)
Requires:       go(github.com/xo/terminfo)
Requires:       go(go.yaml.in/yaml/v4)
Requires:       go(golang.org/x/image)
Requires:       go(golang.org/x/sys)
Requires:       go(gopkg.in/dnaeon/go-vcr.v4)

%description
This repository contains experimental Charmbracelet Go packages covering ANSI
sequence handling, terminal cell buffers, terminal input, PTY abstractions, and
related terminal UI building blocks.

%prep -a
# Align input test expectation with in-tree ansi/kitty (Quite -> Quiet field fix).
sed -i 's/kitty\.Options{ID: 1337, Quite: 1}/kitty.Options{ID: 1337, Quiet: 1}/' input/key_test.go

%files
%doc README*
%license LICENSE*
%{go_sys_gopath}/%{go_import_path}
# Not needed by any package, and their dependencies are not available.
%exclude %{go_sys_gopath}/%{go_import_path}/sshkey

%changelog
%autochangelog
