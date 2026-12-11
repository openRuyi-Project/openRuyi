# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-tuf
%define go_import_path  github.com/theupdateframework/go-tuf
%define go_test_exclude %{go_import_path}/client/python_interop

Name:           go-github-theupdateframework-go-tuf
Version:        0.7.0
Release:        %autorelease
Summary:        Go implementation of The Update Framework (TUF)
License:        BSD-3-Clause
URL:            https://github.com/theupdateframework/go-tuf
#!RemoteAsset:  sha256:7d231689d363106177bc3d651326f6c36d271187c90924bfb87aef58532ff49d
Source0:        https://github.com/theupdateframework/go-tuf/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/flynn/go-docopt)
BuildRequires:  go(github.com/google/gofuzz)
BuildRequires:  go(github.com/secure-systems-lab/go-securesystemslib)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/syndtr/goleveldb)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(gopkg.in/check.v1)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/flynn/go-docopt)
Requires:       go(github.com/secure-systems-lab/go-securesystemslib)
Requires:       go(github.com/syndtr/goleveldb)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/term)

%description
github.com/theupdateframework/go-tuf is the Go implementation of The Update
Framework (TUF) specification for securing software update systems against
compromise.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
