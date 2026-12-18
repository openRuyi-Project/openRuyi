# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           metrics
%define go_import_path  k8s.io/metrics

Name:           go-k8s-metrics
Version:        0.36.2
Release:        %autorelease
Summary:        Kubernetes metrics API type definitions and clients
License:        Apache-2.0
URL:            https://github.com/kubernetes/metrics
#!RemoteAsset:  sha256:2cf18f2f0bec2cda6dd381539a32c2bd69e86375102c035463f7477e6b10526f
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(k8s.io/api)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(k8s.io/client-go)
BuildRequires:  go(k8s.io/code-generator)

Provides:       go(k8s.io/metrics) = %{version}

Requires:       go(k8s.io/api)
Requires:       go(k8s.io/apimachinery)
Requires:       go(k8s.io/client-go)

%description
This library supplies API types and clients for Kubernetes resource,
custom and external metrics. Metrics servers and their consumers can
use these interfaces to exchange pod, node and application measurements.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
