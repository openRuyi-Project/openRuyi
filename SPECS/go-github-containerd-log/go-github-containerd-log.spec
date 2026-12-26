# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           log
%define go_import_path  github.com/containerd/log
%global go2spec_combine 1

%global go_submodules %{expand:
github.com/containerd/log 0.2.0
github.com/containerd/log/otel 0.1.0
}

Name:           go-github-containerd-log
Version:        0.2.0
Release:        %autorelease
Summary:        Context-aware logging package for containerd
License:        Apache-2.0
URL:            https://github.com/containerd/log
# Module: github.com/containerd/log@v0.2.0
#!RemoteAsset:  sha256:e12cd8035cf414f46e557a7e47e507780ed10e82e2e515c4f3eddd9c6b5839c2
Source0:        https://proxy.golang.org/github.com/containerd/log/@v/v0.2.0.zip#/module-0-v0.2.0.zip
# Module: github.com/containerd/log/otel@v0.1.0
#!RemoteAsset:  sha256:42828dda674560656a7e60bec959137d7c8da97dbd106ed36d7ee9b3dec0b98a
Source1:        https://proxy.golang.org/github.com/containerd/log/otel/@v/v0.1.0.zip#/module-1-v0.1.0.zip

BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  coreutils
BuildRequires:  unzip
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/sirupsen/logrus/hooks/slog)
BuildRequires:  go(github.com/sirupsen/logrus/hooks/test)
BuildRequires:  go(go.opentelemetry.io/otel/attribute)
BuildRequires:  go(go.opentelemetry.io/otel/codes)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/sirupsen/logrus/hooks/slog)
Requires:       go(go.opentelemetry.io/otel/attribute)
Requires:       go(go.opentelemetry.io/otel/codes)
Requires:       go(go.opentelemetry.io/otel/trace)

Provides:       go(github.com/containerd/log) = %{version}
Provides:       go(github.com/containerd/log/otel) = 0.1.0

%description
Package log provides context-aware logging helpers used by containerd.

%prep
%setup -q -c -T

unzip -q "%{SOURCE0}" -d module-0
mkdir -p "gopath/src/github.com/containerd/log"
cp -a "module-0/github.com/containerd/log@v0.2.0/." "gopath/src/github.com/containerd/log/"
install -D -p -m 0644 "module-0/github.com/containerd/log@v0.2.0/LICENSE" "licenses/module-0/LICENSE"

unzip -q "%{SOURCE1}" -d module-1
mkdir -p "gopath/src/github.com/containerd/log/otel"
cp -a "module-1/github.com/containerd/log/otel@v0.1.0/." "gopath/src/github.com/containerd/log/otel/"
install -D -p -m 0644 "module-1/github.com/containerd/log/otel@v0.1.0/LICENSE" "licenses/module-1/LICENSE"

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
