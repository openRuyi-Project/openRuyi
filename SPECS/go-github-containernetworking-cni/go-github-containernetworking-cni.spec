# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           cni
%define go_import_path  github.com/containernetworking/cni

Name:           go-github-containernetworking-cni
Version:        1.3.1
Release:        %autorelease
Summary:        CNI library for container networking
License:        Apache-2.0
URL:            https://github.com/containernetworking/cni
#!RemoteAsset:  sha256:98903a1993617c8692bc35cdbd1ed9577f1ea044fa476b0f378566ba8e52e56c
Source0:        https://github.com/containernetworking/cni/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/onsi/ginkgo/v2)
BuildRequires:  go(github.com/onsi/gomega)
BuildRequires:  go(github.com/spf13/cobra)
BuildRequires:  go(github.com/vishvananda/netns)
BuildRequires:  go(go.opentelemetry.io/otel/baggage)
BuildRequires:  go(go.opentelemetry.io/otel/propagation)
BuildRequires:  go(go.opentelemetry.io/otel/trace)

# No importable Go package is installed at this path, so the macro does not generate it.
Provides:       go(github.com/containernetworking/cni) = %{version}

Requires:       go(github.com/spf13/cobra)
Requires:       go(github.com/vishvananda/netns)
Requires:       go(go.opentelemetry.io/otel/baggage)
Requires:       go(go.opentelemetry.io/otel/propagation)
Requires:       go(go.opentelemetry.io/otel/trace)

%description
CNI provides APIs for invoking container network plugins and handling network
configuration and results.

%prep -a
# cnitool is a developer test helper, not an installed CNI plugin. The debug
# plugin is a separate module and is not part of the root library.
rm -rf cnitool plugins/debug

# BuildAt calls go mod init (modules disabled by GO111MODULE=off) and
# downloads historical CNI revisions. Keep all other OBS tests mandatory.
rm libcni/backwards_compatibility_test.go
rm pkg/invoke/get_version_integration_test.go
rm pkg/version/legacy_examples/legacy_examples_test.go
rm pkg/version/testhelpers/testhelpers_test.go

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
