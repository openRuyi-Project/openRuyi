# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           client-go
%define go_import_path  k8s.io/client-go

Name:           go-k8s-client-go
Version:        0.37.0
Release:        %autorelease
Summary:        Kubernetes client libraries for Go
License:        Apache-2.0
URL:            https://github.com/kubernetes/client-go
#!RemoteAsset:  sha256:867dde5bf06cd8a7d300720bcc69a69bda545e57f3173233cde00498d1088f38
Source0:        https://github.com/kubernetes/client-go/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Upstream fixes controller lifetime in the non-metadata transform test.
Patch1000:      1000-fix-nonmeta-controller-test-leak.patch
# Join the other test controllers before locking their fake sources.
Patch2000:      2000-wait-for-controller-test-shutdown.patch

# Current vet rejects legacy Eventf test format strings.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/go-logr/logr)
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/gorilla/websocket)
BuildRequires:  go(github.com/munnerz/goautoneg)
BuildRequires:  go(github.com/peterbourgon/diskv)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(go.uber.org/goleak)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/oauth2)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/streaming)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(k8s.io/client-go) = %{version}
Provides:       go(k8s.io/client-go/discovery) = %{version}
Provides:       go(k8s.io/client-go/dynamic) = %{version}
Provides:       go(k8s.io/client-go/kubernetes) = %{version}
Provides:       go(k8s.io/client-go/plugin) = %{version}
Provides:       go(k8s.io/client-go/rest) = %{version}
Provides:       go(k8s.io/client-go/restmapper) = %{version}
Provides:       go(k8s.io/client-go/testing) = %{version}
Provides:       go(k8s.io/client-go/tools) = %{version}
Provides:       go(k8s.io/client-go/util) = %{version}

Requires:       go(github.com/go-logr/logr)
Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/gorilla/websocket)
Requires:       go(github.com/munnerz/goautoneg)
Requires:       go(github.com/peterbourgon/diskv)
Requires:       go(github.com/spf13/pflag)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/oauth2)
Requires:       go(golang.org/x/term)
Requires:       go(golang.org/x/time)
Requires:       go(google.golang.org/protobuf)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/streaming)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)
Requires:       go(sigs.k8s.io/yaml)

%description
client-go provides the official Kubernetes client libraries for Go.

%check -p
export GODEBUG=asynctimerchan=0,httpmuxgo121=0

%check -a
# Exercise both FIFO modes repeatedly with the upstream goroutine leak checker.
go test -v -vet=off -run '^Test(ReplaceEvents|ResetWatch|StoreResourceVersion|StoreResourceVersionWithNonMetaTransform)$' -count=20 %{go_import_path}/tools/cache

%files
%doc CHANGELOG.md
%doc CONTRIBUTING.md
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
