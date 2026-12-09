# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-pcap
%define go_import_path  github.com/packetcap/go-pcap
%define commit_id       8c87ecf5dbc50ef7378b90ff4e344c28d1e32e82

Name:           go-github-packetcap-go-pcap
Version:        0+git20261201.8c87ecf
Release:        %autorelease
Summary:        Native Go packet capture library
License:        Apache-2.0
URL:            https://github.com/packetcap/go-pcap
#!RemoteAsset:  sha256:7467fc761fa87f7a77621eb540d1b0a37d8f4f2c47e203e3a3d512686dda7438
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Do not reinterpret already formatted diagnostic text.
Patch2000:      2000-use-literal-packet-error-messages.patch

# OBS denies AF_PACKET raw sockets (CAP_NET_RAW); retain filter unit tests.
BuildOption(check):  -skip '^Test_simpleMsg$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/gopacket/gopacket)
BuildRequires:  go(github.com/sirupsen/logrus)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/gopacket/gopacket)
Requires:       go(github.com/sirupsen/logrus)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys/unix)

%description
Go-pcap provides packet capture and filtering without a C library
dependency, with handles compatible with Gopacket.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf cmd

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
