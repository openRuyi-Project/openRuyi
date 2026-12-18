# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path github.com/docker/secrets-engine

%global go_submodules %{expand:
github.com/docker/secrets-engine/client 1.0.0
github.com/docker/secrets-engine/secrets 1.0.0
}

Name:           go-github-docker-secrets-engine
Version:        1.0.0
Release:        %autorelease
Summary:        Go library sources for github.com/docker/secrets-engine
License:        Apache-2.0
URL:            https://github.com/docker/secrets-engine
# Module: github.com/docker/secrets-engine/client@v1.0.0
#!RemoteAsset:  sha256:4bdce1c08d932ec70e3ae92029205ef34e512e150fa0f073ad50e37e50576bcd
Source0:        https://proxy.golang.org/github.com/docker/secrets-engine/client/@v/v1.0.0.zip#/module-0-v1.0.0.zip
# Module: github.com/docker/secrets-engine/secrets@v1.0.0
#!RemoteAsset:  sha256:f1d55ae6427f81ce7926e227612e5714c4b900d4ef0d1e55ca45997f58fbb7cd
Source1:        https://proxy.golang.org/github.com/docker/secrets-engine/secrets/@v/v1.0.0.zip#/module-1-v1.0.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26.11
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/mod/semver)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoreflect)
BuildRequires:  go(google.golang.org/protobuf/reflect/protoregistry)
BuildRequires:  go(google.golang.org/protobuf/runtime/protoimpl)
BuildRequires:  go(google.golang.org/protobuf/types/known/timestamppb)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect/protoreflect)
Requires:       go(google.golang.org/protobuf/runtime/protoimpl)
Requires:       go(google.golang.org/protobuf/types/known/timestamppb)

Provides:       go(github.com/docker/secrets-engine) = %{version}
Provides:       go(github.com/docker/secrets-engine/client) = %{version}
Provides:       go(github.com/docker/secrets-engine/secrets) = %{version}

%description
Go client and shared API definitions for the Docker secrets engine.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/docker/secrets-engine/client"
cp -a "module-0/github.com/docker/secrets-engine/client@v1.0.0/." "gopath/src/github.com/docker/secrets-engine/client/"
install -D -p -m 0644 "module-0/github.com/docker/secrets-engine/client@v1.0.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/docker/secrets-engine/secrets"
cp -a "module-1/github.com/docker/secrets-engine/secrets@v1.0.0/." "gopath/src/github.com/docker/secrets-engine/secrets/"
install -D -p -m 0644 "module-1/github.com/docker/secrets-engine/secrets@v1.0.0/LICENSE" "licenses/module-1/LICENSE"

%build

%install
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
mkdir -p "%{buildroot}%{go_sys_gopath}/%{go_import_path}"
cp -a "gopath/src/%{go_import_path}/." "%{buildroot}%{go_sys_gopath}/%{go_import_path}/"
%go_generate_provides -i %{go_import_path} -v %{version}

%check
export GO111MODULE=off GOWORK=off GOTOOLCHAIN=local GOFLAGS= GOEXPERIMENT=
export GOPROXY=off GOSUMDB=off
export GOPATH="$PWD/gopath:%{gopath}"
export GOCACHE="$PWD/.gocache"
%{__go} test %{go_test_flags_default} "%{go_import_path}/..."

%files
%license licenses/
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
