# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           sample-controller
%define go_import_path  k8s.io/sample-controller

Name:           go-k8s-sample-controller
Version:        0.36.2
Release:        %autorelease
Summary:        Example Kubernetes controller and generated client libraries
License:        Apache-2.0
URL:            https://github.com/kubernetes/sample-controller
#!RemoteAsset:  sha256:51ea04f5a04618b41a6c5ba9ab8611331c3ab07c46ee01644961431eaa92355e
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/time)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/klog/v2)
BuildRequires:  go(k8s.io/kube-openapi)
BuildRequires:  go(k8s.io/utils)
BuildRequires:  go(sigs.k8s.io/structured-merge-diff/v6)

Provides:       go(k8s.io/sample-controller) = %{version}

Requires:       go(golang.org/x/time)
Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/client-go)
Requires:       go(k8s.io/klog/v2)
Requires:       go(k8s.io/kube-openapi)
Requires:       go(sigs.k8s.io/structured-merge-diff/v6)

%description
The Kubernetes sample controller provides example resource types and
generated clients, informers, and listers for controller development.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
