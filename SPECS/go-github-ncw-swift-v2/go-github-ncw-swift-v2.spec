# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           swift
%define go_import_path  github.com/ncw/swift/v2
# The Rackspace extension requires cloud credentials; select its live tests below.
%define go_test_exclude %{go_import_path}/rs

Name:           go-github-ncw-swift-v2
Version:        2.0.5
Release:        %autorelease
Summary:        OpenStack Swift client for Go
License:        MIT
URL:            https://github.com/ncw/swift
#!RemoteAsset:  sha256:1d139a85bd59eb6edcc57bcfdb3679f57e734131a0991d7c31a2250c5c5f1f6c
Source0:        https://github.com/ncw/swift/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: format container structures as values
Patch2000:      2000-format-container-values.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This library accesses OpenStack Swift and compatible object storage
services, including authentication, containers, and object transfers.

%check -a
# These seven entries require a live Rackspace Cloud Files account.
# Compile the complete extension while retaining any other tests.
%__go test %{go_test_flags_default} -skip '^(TestAuthenticate|TestContainerCreate|TestCDNEnable|TestOnReAuth|TestCDNMeta|TestCDNDisable|TestContainerDelete)$' %{go_import_path}/rs

%files
%doc README.md
%license COPYING
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
