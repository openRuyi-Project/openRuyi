# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           json-canonicalization
%define go_import_path  github.com/cyberphone/json-canonicalization
%define commit_id       19d51d7fe467d4706a3ff08adf8a748f29fc21e0

Name:           go-github-cyberphone-json-canonicalization
Version:        0+git20261128.19d51d7
Release:        %autorelease
Summary:        RFC 8785 JSON Canonicalization Scheme (JCS) library for Go
License:        Apache-2.0
URL:            https://github.com/cyberphone/json-canonicalization
#!RemoteAsset:  sha256:19bd1bbd149f7a70a416d8d18aa62fc933b809fc9171147d9b6c32da6163f0fa
Source0:        https://github.com/cyberphone/json-canonicalization/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}
Provides:       go(%{go_import_path}/go/src/webpki.org/jsoncanonicalizer) = %{version}

%description
cyberphone/json-canonicalization implements JSON Canonicalization Scheme (JCS,
RFC 8785) serialization for producing deterministic UTF-8 JSON outputs for
cryptographic signatures.

%prep -a
# Remove non-Go language implementations and standalone pre-modules GOPATH test drivers.
rm -rf browsers dotnet java node-es6 python3 testdata go/test

%check -p
# Verify the standalone JCS package builds cleanly under legacy GOPATH layout as well.
GO111MODULE=off GOPATH=%{_builddir}/%{name}-%{version}/go %{__go} build webpki.org/jsoncanonicalizer

%files
%doc README.md go/README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
