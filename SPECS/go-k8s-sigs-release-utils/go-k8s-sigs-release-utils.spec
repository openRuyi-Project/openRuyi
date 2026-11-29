# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           release-utils
%define go_import_path  sigs.k8s.io/release-utils

Name:           go-k8s-sigs-release-utils
Version:        0.12.5
Release:        %autorelease
Summary:        Shared Kubernetes release engineering utilities for Go
License:        Apache-2.0
URL:            https://github.com/kubernetes-sigs/release-utils
#!RemoteAsset:  sha256:b6e6d21d6a2fb811868aab9873ea413246194da64ae929a77f4557b2a68ab243
Source0:        https://github.com/kubernetes-sigs/release-utils/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Disable Go 1.26 vet %w check and skip tests probing host package managers absent from buildroots.
BuildOption(check):  -vet=off -skip '^TestPackagesAvailable(Success|Failure)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/avast/retry-go/v4)
BuildRequires:  go(github.com/blang/semver/v4)
BuildRequires:  go(github.com/common-nighthawk/go-figure)
BuildRequires:  go(github.com/magefile/mage)
BuildRequires:  go(github.com/moby/term)
BuildRequires:  go(github.com/nozzle/throttler)
BuildRequires:  go(github.com/olekukonko/tablewriter) >= 1.0.0
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(k8s.io/utils)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/avast/retry-go/v4)
Requires:       go(github.com/blang/semver/v4)
Requires:       go(github.com/common-nighthawk/go-figure)
Requires:       go(github.com/magefile/mage)
Requires:       go(github.com/moby/term)
Requires:       go(github.com/nozzle/throttler)
Requires:       go(github.com/olekukonko/tablewriter) >= 1.0.0
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(github.com/spf13/cobra)
Requires:       go(k8s.io/utils)

%description
sigs.k8s.io/release-utils provides reusable version, command execution, HTTP
agent, hashing, tarball, environment, and logging helpers for Go CLI tools.

%prep -a
# Remove CI/mage release automation helpers requiring external uwu-tools/magex.
rm -rf mage internal/tools

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
