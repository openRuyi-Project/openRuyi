# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           memconn
%define go_import_path  github.com/akutz/memconn

Name:           go-github-akutz-memconn
Version:        0.1.0
Release:        %autorelease
Summary:        In-memory network connections for Go
License:        Apache-2.0
URL:            https://github.com/akutz/memconn
#!RemoteAsset:  sha256:0329550915154df1578c5021755fd69180cf837144c92bea5176d1caee785a46
Source0:        https://github.com/akutz/memconn/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# https://github.com/akutz/memconn/pull/16
Patch2000:      2000-generate-current-tls-test-certificates.patch
# v0.1.0 can reorder consecutive buffered writes, corrupting TLS records.
# Upstream fe127b1 removes CopyOnWrite and changes the buffer size API.
# Keep the v0.1.0 API and regression-test ordering independently of TLS.
Patch2001:      2001-preserve-buffered-write-order.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
MemConn implements named in-memory connections and listeners using the
standard Go net interfaces, with buffered and unbuffered transports.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
