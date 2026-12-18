# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           component-helpers
%define go_import_path  k8s.io/component-helpers

Name:           go-k8s-component-helpers
Version:        0.36.2
Release:        %autorelease
Summary:        Shared Go helpers for Kubernetes components
License:        Apache-2.0
URL:            https://github.com/kubernetes/component-helpers
#!RemoteAsset:  sha256:ac508f855da4cb6ca35e3e95e10ff2bfbf8a8d891c683ac70746d427c05384de
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go >= 1.26
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)

Provides:       go(k8s.io/component-helpers) = %{version}

Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)

%description
This package contains reusable functions for Kubernetes component authors,
including helpers for scheduling, leases, and storage.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
