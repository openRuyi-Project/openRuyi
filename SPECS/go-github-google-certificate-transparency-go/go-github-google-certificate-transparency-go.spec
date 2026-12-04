# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           certificate-transparency-go
%define go_import_path  github.com/google/certificate-transparency-go

Name:           go-github-google-certificate-transparency-go
Version:        1.4.0
Release:        %autorelease
Summary:        Certificate Transparency client, parser, and verification library for Go
License:        Apache-2.0
URL:            https://github.com/google/certificate-transparency-go
#!RemoteAsset:  sha256:57caffdd500237909a742f568eeca21820539449815e0da35842f279ea2a5551
Source0:        https://github.com/google/certificate-transparency-go/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet format checks on loglist3_test.go pointer formatting.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/kylelemons/godebug)
BuildRequires:  go(github.com/sergi/go-diff)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/transparency-dev/merkle)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(k8s.io/klog/v2)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/spf13/pflag)
Requires:       go(github.com/transparency-dev/merkle)
Requires:       go(golang.org/x/crypto)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/protobuf)
Requires:       go(k8s.io/klog/v2)

%description
github.com/google/certificate-transparency-go provides Go libraries for
parsing, validating, and querying Certificate Transparency (RFC 6962) logs,
signed certificate timestamps, and X.509 structures.

%prep -a
# Remove Trillian-dependent log server/scanner tools; keep core CT libraries.
rm -rf ctutil/sctscan integration preload/preloader scanner scripts submission tools trillian

%files
%doc CHANGELOG.md README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
