# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           component-helpers
%define go_import_path  k8s.io/component-helpers

Name:           go-k8s-component-helpers
Version:        0.37.0
Release:        %autorelease
Summary:        Shared helpers for Kubernetes components
License:        Apache-2.0
URL:            https://github.com/kubernetes/component-helpers
#!RemoteAsset:  sha256:dfe59e9b0c8bf727c5eb85cc4d50c77a7eca4c7d57b95d551cf57f3c00278291
Source0:        https://github.com/kubernetes/component-helpers/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(k8s.io/api) >= 0.37.0
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/client-go) >= 0.37.0
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/utils)

Provides:       go(k8s.io/component-helpers) = %{version}

Requires:       go(k8s.io/api) >= 0.37.0
Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/client-go) >= 0.37.0
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/utils)

%description
This package provides shared helpers for Kubernetes authentication,
resource scheduling, node configuration and volume management.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
