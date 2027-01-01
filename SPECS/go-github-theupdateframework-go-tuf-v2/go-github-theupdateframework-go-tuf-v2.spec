# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-tuf
%define go_import_path  github.com/theupdateframework/go-tuf/v2
%define go_test_exclude %{go_import_path}/metadata/fetcher

Name:           go-github-theupdateframework-go-tuf-v2
Version:        2.4.2
Release:        %autorelease
Summary:        The Update Framework (TUF) v2 implementation for Go
License:        Apache-2.0
URL:            https://github.com/theupdateframework/go-tuf
#!RemoteAsset:  sha256:5bf00939c785692d540a904d838e3b4f94fc5fddd2119cc69fecda08ee24aba7
Source0:        https://github.com/theupdateframework/go-tuf/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cenkalti/backoff/v5)
BuildRequires:  go(github.com/go-logr/stdr)
BuildRequires:  go(github.com/secure-systems-lab/go-securesystemslib)
BuildRequires:  go(github.com/sigstore/sigstore)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cenkalti/backoff/v5)
Requires:       go(github.com/secure-systems-lab/go-securesystemslib)
Requires:       go(github.com/sigstore/sigstore)

%description
github.com/theupdateframework/go-tuf/v2 implements The Update Framework (TUF)
specification in Go for secure metadata signing, key rotation, and target
verification.

%prep -a
rm -rf examples

%files
%doc README.md
%license LICENSE NOTICE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
