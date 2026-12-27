# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cloudmock
%define go_import_path  github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock
# Keep %check scoped to this module so GOPATH-mode tests do not scan sibling
# modules from the archive. - HNO3Miracle
%define go_test_include %{go_import_path}

Name:           go-github-googlecloudplatform-opentelemetry-operations-go-internal-cloudmock
Version:        0.62.0
Release:        %autorelease
Summary:        Cloud mock helpers for OpenTelemetry Google Cloud tests
License:        Apache-2.0
URL:            https://github.com/GoogleCloudPlatform/opentelemetry-operations-go
#!RemoteAsset:  sha256:c7e0723dd0743c2b89bf107ce908d7766e2f9b5af3e62a996aebcdf39ceb2d1a
Source0:        https://github.com/GoogleCloudPlatform/opentelemetry-operations-go/archive/refs/tags/internal/cloudmock/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go(cloud.google.com/go/logging)
BuildRequires:  go(cloud.google.com/go/longrunning)
BuildRequires:  go(cloud.google.com/go/monitoring)
BuildRequires:  go(cloud.google.com/go/trace)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(google.golang.org/genproto)
BuildRequires:  go(google.golang.org/genproto/googleapis/rpc)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(google.golang.org/protobuf)
BuildRequires:  go-rpm-macros

Provides:       go(github.com/GoogleCloudPlatform/opentelemetry-operations-go/internal/cloudmock) = %{version}

Requires:       go(cloud.google.com/go/logging)
Requires:       go(cloud.google.com/go/monitoring)
Requires:       go(cloud.google.com/go/trace)
Requires:       go(google.golang.org/genproto)
Requires:       go(google.golang.org/grpc)
Requires:       go(google.golang.org/protobuf)

%description
This package provides cloud mock helpers for OpenTelemetry Google Cloud tests.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}
# Not needed by any package, and their dependencies are not available.
%exclude %{go_sys_gopath}/%{go_import_path}/e2e-test-server
%exclude %{go_sys_gopath}/%{go_import_path}/exporter/collector

%changelog
%autochangelog
