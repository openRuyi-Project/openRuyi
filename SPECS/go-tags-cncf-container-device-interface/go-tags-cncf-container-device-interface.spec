# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global go2spec_combine 1
%global go_import_path tags.cncf.io/container-device-interface

%global go_submodules %{expand:
tags.cncf.io/container-device-interface 1.1.2
tags.cncf.io/container-device-interface/specs-go 1.1.1
}

Name:           go-tags-cncf-container-device-interface
Version:        1.1.2
Release:        %autorelease
Summary:        Go library sources for tags.cncf.io/container-device-interface
License:        Apache-2.0
URL:            https://github.com/cncf-tags/container-device-interface
# Module: tags.cncf.io/container-device-interface@v1.1.2
#!RemoteAsset:  sha256:4dae9b7517c5098c58eca3041f9b0f3f1150b4afcd87c4b2a93532e696dbe972
Source0:        https://proxy.golang.org/tags.cncf.io/container-device-interface/@v/v1.1.2.zip#/module-0-v1.1.2.zip
# Module: tags.cncf.io/container-device-interface/specs-go@v1.1.1
#!RemoteAsset:  sha256:e3d3c8efa788f934af18f280b90bfc71507ceff2c2b3de8d1635ca8b58afe506
Source1:        https://proxy.golang.org/tags.cncf.io/container-device-interface/specs-go/@v/v1.1.1.zip#/module-1-v1.1.1.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.23
BuildRequires:  go-rpm-macros >= 0.3
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/fsnotify/fsnotify)
BuildRequires:  go(github.com/opencontainers/runtime-spec/specs-go)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(go.yaml.in/yaml/v3)
BuildRequires:  go(golang.org/x/sys/unix)

# These module roots hold no Go package, so the macro does not generate them.
Provides:       go(tags.cncf.io/container-device-interface) = 1.1.2

Requires:       go(github.com/fsnotify/fsnotify)
Requires:       go(github.com/opencontainers/runtime-spec/specs-go)
Requires:       go(go.yaml.in/yaml/v3)
Requires:       go(golang.org/x/sys/unix)

Provides:       go(tags.cncf.io/container-device-interface/specs-go) = 1.1.1
Provides:       go(tags.cncf.io/container-device-interface/pkg/cdi) = %{version}
Provides:       go(tags.cncf.io/container-device-interface/pkg/parser) = %{version}

%description
Container Device Interface (CDI) specification and Go libraries, including
specs-go and pkg packages.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/tags.cncf.io/container-device-interface"
cp -a "module-0/tags.cncf.io/container-device-interface@v1.1.2/." "gopath/src/tags.cncf.io/container-device-interface/"
install -D -p -m 0644 "module-0/tags.cncf.io/container-device-interface@v1.1.2/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/tags.cncf.io/container-device-interface/specs-go"
cp -a "module-1/tags.cncf.io/container-device-interface/specs-go@v1.1.1/." "gopath/src/tags.cncf.io/container-device-interface/specs-go/"
install -D -p -m 0644 "module-1/tags.cncf.io/container-device-interface/specs-go@v1.1.1/LICENSE" "licenses/module-1/LICENSE"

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
