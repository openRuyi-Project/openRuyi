# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           distribution
%define go_import_path  github.com/docker/distribution

# These tests need out-of-tree storage drivers, live registry services, or
# contain an old vendored panicwrap that needs syscall.Dup2 on riscv64.
# FIXME: Patch panicwrap for riscv64 (use Dup3) and re-enable cmd/registry.
%define go_test_exclude %{shrink:
    github.com/docker/distribution/health/checks
    github.com/docker/distribution/cmd/registry
}
# Registry tests require storage backends and network services unavailable in OBS.
%define go_test_exclude_glob %{go_import_path}/registry*

Name:           go-github-docker-distribution
Version:        2.8.3
Release:        %autorelease
Summary:        Will define the interfaces for the components of docker distribution
License:        Apache-2.0
URL:            https://github.com/docker/distribution
#!RemoteAsset:  sha256:c44841796ff59d8b4d62c7f86b58a0fb8f6e60b887a974758cc90079dca628ba
Source0:        https://github.com/docker/distribution/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/docker/distribution) = %{version}

%description
Go libraries and specifications for the Docker Registry distribution.

%install -a
# Upstream vendor copies must not shadow distribution Go modules in GOPATH mode.
rm -rf %{buildroot}%{go_sys_gopath}/%{go_import_path}/vendor

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
