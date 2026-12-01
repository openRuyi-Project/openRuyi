# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           log
%define go_import_path  github.com/containerd/log
%define otel_version    0.1.0

Name:           go-github-containerd-log
Version:        0.2.0
Release:        %autorelease
Summary:        Context-aware logging package for containerd
License:        Apache-2.0
URL:            https://github.com/containerd/log
#!RemoteAsset:  sha256:cf5bc961b0f85429560058ce3ea416d61ed7808a4e741fb905f8e50fc48a692c
Source0:        https://github.com/containerd/log/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(go.opentelemetry.io/otel)
BuildRequires:  go(go.opentelemetry.io/otel/trace)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/containerd/log) = %{version}
Provides:       go(github.com/containerd/log/otel) = %{otel_version}

Requires:       go(github.com/sirupsen/logrus)
Requires:       go(go.opentelemetry.io/otel)
Requires:       go(go.opentelemetry.io/otel/trace)
Requires:       go(golang.org/x/sys)

%description
Package log provides context-aware logging helpers used by containerd.

%check -a
%{go_common}
cd %{_builddir}/go/src/%{go_import_path}
%{__go} test %{go_test_flags_default} ./otel/...

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
