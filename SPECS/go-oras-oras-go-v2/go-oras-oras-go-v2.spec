# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           oras-go
%define go_import_path  oras.land/oras-go/v2

Name:           go-oras-oras-go-v2
Version:        2.6.0
Release:        %autorelease
Summary:        ORAS Go client library v2 for OCI artifacts
License:        Apache-2.0
URL:            https://github.com/oras-project/oras-go
#!RemoteAsset:  sha256:d0f291a44947b9edab58babcb4dc9cf52d44e88717f7a57562f55b80f8cc3c74
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# registry/remote/credentials runs external docker-credential-* helper binaries
# which are not installed in the offline RPM build environment.
BuildOption(check):  -skip '^TestNewStore$|^TestStore_'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(golang.org/x/sync)

Provides:       go(oras.land/oras-go/v2) = %{version}

Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(golang.org/x/sync)

%description
oras-go v2 is the Go library implementation of OCI Registry As Storage (ORAS)
for pushing, pulling, copying, and managing artifacts in OCI registries.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
