# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           imgcrypt
%define go_import_path  github.com/containerd/imgcrypt

Name:           go-github-containerd-imgcrypt
Version:        1.1.8
Release:        %autorelease
Summary:        OCI image encryption extension for containerd
License:        Apache-2.0
URL:            https://github.com/containerd/imgcrypt
#!RemoteAsset:  sha256:73f887e4a4bc58fa982229085482fbcc626e8c94c29df07dcf457ce1e4345027
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Microsoft/go-winio)
BuildRequires:  go(github.com/Microsoft/hcsshim)
BuildRequires:  go(github.com/containerd/console)
BuildRequires:  go(github.com/containerd/containerd)
BuildRequires:  go(github.com/containerd/go-cni)
BuildRequires:  go(github.com/containerd/typeurl)
BuildRequires:  go(github.com/containers/ocicrypt)
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/opencontainers/image-spec)
BuildRequires:  go(github.com/opencontainers/runtime-spec)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/urfave/cli)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(google.golang.org/grpc)

Provides:       go(github.com/containerd/imgcrypt) = %{version}

Requires:       go(github.com/Microsoft/go-winio)
Requires:       go(github.com/Microsoft/hcsshim)
Requires:       go(github.com/containerd/console)
Requires:       go(github.com/containerd/containerd)
Requires:       go(github.com/containerd/go-cni)
Requires:       go(github.com/containerd/typeurl)
Requires:       go(github.com/containers/ocicrypt)
Requires:       go(github.com/gogo/protobuf)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/opencontainers/image-spec)
Requires:       go(github.com/opencontainers/runtime-spec)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/urfave/cli)
Requires:       go(golang.org/x/sync)
Requires:       go(google.golang.org/grpc)

%description
imgcrypt provides the OCI image encryption client and ctd-encoder library
packages for containerd v1.

%prep -a
rm -rf vendor
# Adapt imgcrypt v1.1.8 to containerd v1.7 typeurl/v2.Any (Value -> GetValue(), non-gogo ApplyConfig payloads).
sed -i 's/info\.Spec\.Value/info.Spec.GetValue()/' cmd/ctr/commands/containers/containers.go
sed -i 's/if !processorPayloadsUseGogo/if processorPayloadsUseGogo/' images/encryption/payload_test.go

%files
%doc CHANGES README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
