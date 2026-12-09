# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gopacket
%define go_import_path  github.com/gopacket/gopacket

# The optional PF_RING backend needs native headers absent from openruyi.
# Retain its source; validate libpcap and all other supported backends.
%define go_test_exclude_glob %{go_import_path}/pfring

Name:           go-github-gopacket-gopacket
Version:        1.2.0
Release:        %autorelease
Summary:        Packet decoding and capture libraries for Go
License:        BSD-3-Clause
URL:            https://github.com/gopacket/gopacket
#!RemoteAsset:  sha256:fde465756049ea38215055a41284d5418a33ce41af42d19b15c55ea72dc1dbaa
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Use numeric diagnostics for DNS priority and weight fields.
Patch2000:      2000-fix-dns-test-format.patch
# Validate equivalent BPF output produced by newer system libpcap.
Patch2001:      2001-check-compiled-bpf-semantics.patch

# OBS denies creating veth interfaces (CAP_NET_ADMIN).
BuildOption(check):  -skip '^TestRouting$|^TestEthernetHandle_Close_WithTimeout$|^TestEthernetHandle_Close_WithCancel$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  libpcap-devel
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(github.com/vishvananda/netns)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       libpcap-devel
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys/unix)

%description
Gopacket provides packet decoding, capture, filtering and reassembly
for network protocols and packet capture files.

%prep -a
# Upstream examples and demonstration commands are separate from the library.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
