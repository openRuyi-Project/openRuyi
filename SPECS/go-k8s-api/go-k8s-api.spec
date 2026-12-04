# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           api
%define go_import_path  k8s.io/api

Name:           go-k8s-api
Version:        0.37.0
Release:        %autorelease
Summary:        Canonical Kubernetes API definitions for Go
License:        Apache-2.0
URL:            https://github.com/kubernetes/api
#!RemoteAsset:  sha256:3f29318501ad5e799087bab4841867ef8f98ba7d112002f57c1aff5c0e13f0b4
Source0:        https://github.com/kubernetes/api/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(k8s.io/apimachinery) >= 0.37.0
BuildRequires:  go(k8s.io/klog/v2)

Provides:       go(k8s.io/api) = %{version}
Provides:       go(k8s.io/api/apps/v1) = %{version}
Provides:       go(k8s.io/api/core/v1) = %{version}
Provides:       go(k8s.io/api/rbac/v1) = %{version}

Requires:       go(k8s.io/apimachinery) >= 0.37.0
Requires:       go(k8s.io/klog/v2)

%description
api provides canonical Kubernetes API type definitions for Go.

%files
%doc CONTRIBUTING.md
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
