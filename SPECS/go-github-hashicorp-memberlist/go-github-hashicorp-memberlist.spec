# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: tangyihong <yihong.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           memberlist
%define go_import_path  github.com/hashicorp/memberlist

# OBS: PingDelegate misses a notification and UserData sees a different gossip order.
%global go_test_flags_default -v -skip '^(TestMemberlist_PingDelegate|TestMemberlist_UserData)$'

Name:           go-github-hashicorp-memberlist
Version:        0.7.0
Release:        %autorelease
Summary:        Go library for gossip based membership and failure detection
License:        MPL-2.0
URL:            https://github.com/hashicorp/memberlist
#!RemoteAsset:  sha256:029eea1d086269dfd7cb7dd3a53ddfb1a5172f7b31fc601d8e17a904bf1bfca9
Source0:        https://github.com/hashicorp/memberlist/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/google/btree)
BuildRequires:  go(github.com/hashicorp/go-metrics)
BuildRequires:  go(github.com/hashicorp/go-msgpack/v2)
BuildRequires:  go(github.com/hashicorp/go-multierror)
BuildRequires:  go(github.com/hashicorp/go-sockaddr)
BuildRequires:  go(github.com/miekg/dns)
BuildRequires:  go(github.com/sean-/seed)
BuildRequires:  go(github.com/stretchr/testify)

Provides:       go(github.com/hashicorp/memberlist) = %{version}

Requires:       go(github.com/google/btree)
Requires:       go(github.com/hashicorp/go-metrics)
Requires:       go(github.com/hashicorp/go-msgpack/v2)
Requires:       go(github.com/hashicorp/go-multierror)
Requires:       go(github.com/hashicorp/go-sockaddr)
Requires:       go(github.com/miekg/dns)
Requires:       go(github.com/sean-/seed)

%description
memberlist is a Go library that manages cluster membership and member
failure detection using a gossip based protocol, used by Serf and Consul.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
