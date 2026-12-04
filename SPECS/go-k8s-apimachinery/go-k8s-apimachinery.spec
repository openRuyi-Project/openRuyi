# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           apimachinery
%define go_import_path  k8s.io/apimachinery

Name:           go-k8s-apimachinery
Version:        0.37.0
Release:        %autorelease
Summary:        Shared Kubernetes API machinery for Go
License:        Apache-2.0
URL:            https://github.com/kubernetes/apimachinery
#!RemoteAsset:  sha256:b8041a0d3012554193e1334a8df83085d6f294cc8cfc66595e7aecef5c587a54
Source0:        https://github.com/kubernetes/apimachinery/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
# Shared OpenAPI test fixture omitted from standalone staging repositories.
#!RemoteAsset:  sha256:956ddae3b12acc08a715aea0411a168a36d5989b3e7185deeb6bf46b7dac19cf
Source1:        https://github.com/kubernetes/kubernetes/archive/refs/tags/v1.37.0.tar.gz#/kubernetes-1.37.0.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/fxamacker/cbor/v2)
BuildRequires:  go(github.com/google/gnostic-models)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/google/uuid)
BuildRequires:  go(github.com/mxk/go-flowrate)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/spf13/pflag)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(gopkg.in/evanphx/json-patch.v4)
BuildRequires:  go(gopkg.in/inf.v0)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/streaming)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/json)
BuildRequires:  go(sigs.k8s.io/randfill)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(k8s.io/apimachinery) = %{version}
Provides:       go(k8s.io/apimachinery/pkg) = %{version}
Provides:       go(k8s.io/apimachinery/pkg/version) = %{version}

Requires:       go(github.com/fxamacker/cbor/v2)
Requires:       go(github.com/google/gnostic-models)
Requires:       go(github.com/google/go-cmp)
Requires:       go(github.com/google/uuid)
Requires:       go(github.com/mxk/go-flowrate)
Requires:       go(github.com/pmezard/go-difflib)
Requires:       go(github.com/spf13/pflag)
Requires:       go(golang.org/x/net)
Requires:       go(gopkg.in/evanphx/json-patch.v4)
Requires:       go(gopkg.in/inf.v0)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(k8s.io/streaming)
Requires:       go(k8s.io/utils)
Requires:       go(sigs.k8s.io/json)
Requires:       go(sigs.k8s.io/randfill)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)
Requires:       go(sigs.k8s.io/yaml)

%description
apimachinery provides shared Kubernetes API machinery types and helpers for Go.

%check -p
install -d %{_builddir}/api/openapi-spec
tar -xOf %{SOURCE1} kubernetes-1.37.0/api/openapi-spec/swagger.json \
    > %{_builddir}/api/openapi-spec/swagger.json
export GODEBUG=asynctimerchan=0,httpmuxgo121=0

%files
%doc CONTRIBUTING.md
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
