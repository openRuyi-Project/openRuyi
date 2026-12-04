# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           goresctrl
%define go_import_path  github.com/intel/goresctrl
%ifnarch x86_64
# Intel Speed Select Technology (pkg/sst) ioctl structs are x86_64-only upstream.
%define go_test_exclude %{go_import_path}/pkg/sst
%endif

Name:           go-github-intel-goresctrl
Version:        0.5.0
Release:        %autorelease
Summary:        Go resource management helper library for Linux resctrl and container runtimes
License:        Apache-2.0
URL:            https://github.com/intel/goresctrl
#!RemoteAsset:  sha256:62fd444152b81dcbac1d21d1b47340464359146b3292dfb1b6d7ee5853ea5afa
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects non-constant fmt.Errorf format strings in pkg/rdt/info.go,
# and real_block_devices expects /dev/sda absent inside the OBS chroot.
BuildOption(check):  -vet=off -skip '^TestConfigurableBlockDevices$/^real_block_devices$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/opencontainers/runtime-spec)
BuildRequires:  go(github.com/prometheus/client_golang)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(k8s.io/apimachinery)
BuildRequires:  go(sigs.k8s.io/yaml)

Provides:       go(github.com/intel/goresctrl) = %{version}

Requires:       go(github.com/opencontainers/runtime-spec)
Requires:       go(github.com/prometheus/client_golang)
Requires:       go(golang.org/x/sys)
Requires:       go(k8s.io/apimachinery)
Requires:       go(sigs.k8s.io/yaml)

%description
goresctrl provides a Go library for configuring Linux Intel RDT / resctrl,
block I/O throttling, and container runtime resource controls.

%prep -a
# cmd/ contains standalone diagnostic examples not imported by runtime libraries.
rm -rf cmd

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
