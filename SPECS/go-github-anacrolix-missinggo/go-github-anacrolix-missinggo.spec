# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           missinggo
%define go_import_path  github.com/anacrolix/missinggo

Name:           go-github-anacrolix-missinggo
Version:        1.1.0
Release:        %autorelease
Summary:        Supplementary Go utility libraries
License:        MIT
URL:            https://github.com/anacrolix/missinggo
#!RemoteAsset:  sha256:d4fcf35b02426853525007a101bbae131fa7731b5229564a306beefda54fef0b
Source0:        https://github.com/anacrolix/missinggo/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Use deterministic deadlines when checking timer drains.
Patch2000:      2000-use-deterministic-timer-deadlines.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/RoaringBitmap/roaring)
BuildRequires:  go(github.com/anacrolix/envpprof)
BuildRequires:  go(github.com/bradfitz/iter)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/docopt/docopt-go)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/glycerine/go-unsnap-stream)
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/google/btree)
BuildRequires:  go(github.com/huandu/xstrings)
BuildRequires:  go(github.com/jtolds/gls)
BuildRequires:  go(github.com/philhofer/fwd)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/ryszard/goskiplist)
BuildRequires:  go(github.com/smartystreets/assertions)
BuildRequires:  go(github.com/smartystreets/goconvey)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/tinylib/msgp)
BuildRequires:  go(github.com/willf/bitset)

Provides:       go(%{go_import_path}) = %{version}

%description
Missinggo provides data structures, network helpers, filesystem tools,
and other utilities supplementing the Go standard library.

%prep -a
# The filesystem demonstration commands are not part of the library API.
rm -rf cmd

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
