# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           in-toto-golang
%define go_import_path  github.com/in-toto/in-toto-golang

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-in-toto-in-toto-golang
Version:        0.11.0
Release:        %autorelease
Summary:        Go implementation of the
License:        Apache-2.0
URL:            https://github.com/in-toto/in-toto-golang
#!RemoteAsset:  sha256:4fd6de745a1bf355d8b7d563bf9c532fe32084a8d69f205b053f9e59652f841b
Source0:        https://github.com/in-toto/in-toto-golang/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/in-toto/attestation)
BuildRequires:  go(github.com/secure-systems-lab/go-securesystemslib)
BuildRequires:  go(github.com/shibumi/go-pathspec)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spiffe/go-spiffe/v2)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/grpc/codes)
BuildRequires:  go(google.golang.org/grpc/metadata)
BuildRequires:  go(google.golang.org/grpc/status)

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/in-toto/in-toto-golang) = %{version}

Requires:       go(github.com/in-toto/attestation)
Requires:       go(github.com/secure-systems-lab/go-securesystemslib)
Requires:       go(github.com/shibumi/go-pathspec)
Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spiffe/go-spiffe/v2)
Requires:       go(github.com/stretchr/testify)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/grpc/codes)
Requires:       go(google.golang.org/grpc/metadata)
Requires:       go(google.golang.org/grpc/status)

%description
Go implementation of the in-toto supply-chain integrity framework.

%install -a
# Remove an ELF test fixture that cannot be shipped in a noarch package.
rm -f %{buildroot}%{go_sys_gopath}/%{go_import_path}/test/data/helloworld

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
