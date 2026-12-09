# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yihong <yihong.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gophercloud
%define go_import_path  github.com/gophercloud/gophercloud/v2

Name:           go-github-gophercloud-gophercloud-v2
Version:        2.15.0
Release:        %autorelease
Summary:        OpenStack SDK for Go
License:        Apache-2.0
URL:            https://github.com/gophercloud/gophercloud
#!RemoteAsset:  sha256:b3c9a06a7cd1b0f47ba255b1f01e3dae6388c1ac7eabfcf222125989e1d21588
Source0:        https://github.com/gophercloud/gophercloud/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(gopkg.in/yaml.v2)

Requires:       go(golang.org/x/crypto)
Requires:       go(gopkg.in/yaml.v2)

%description
Gophercloud is an OpenStack Go SDK. It provides typed clients for the
OpenStack Identity, Compute, Networking and Load Balancer APIs and is
used by Prometheus' OpenStack service discovery.

%files
%doc README*
%license LICENSE*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
