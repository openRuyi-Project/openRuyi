# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-tc
%define go_import_path  github.com/florianl/go-tc
%define commit_id       7926c32f72995fc66e19c08472d8e39bbc23c7fa

Name:           go-github-florianl-go-tc
Version:        0+git20240822.7926c32
Release:        %autorelease
Summary:        Linux traffic control interface for Go
License:        MIT
URL:            https://github.com/florianl/go-tc
#!RemoteAsset:  sha256:4d94b6ee07a679baeddb0ffd36221910157804fd5a657231b0137781b0f29c93
Source0:        https://github.com/florianl/go-tc/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Go 1.27 vet rejects two legacy example names; the examples still compile.
BuildOption(check):  -vet=off

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cilium/ebpf)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/josharian/native)
BuildRequires:  go(github.com/jsimonetti/rtnetlink)
BuildRequires:  go(github.com/mdlayher/netlink)
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/josharian/native)
Requires:       go(github.com/mdlayher/netlink)
Requires:       go(golang.org/x/sys)

%description
Go-tc manages Linux traffic control queuing disciplines, classes, filters
and actions through netlink.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
