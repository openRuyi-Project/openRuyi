# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           uplink
%define go_import_path  storj.io/uplink

Name:           go-storj-uplink
Version:        1.14.5
Release:        %autorelease
Summary:        Storj object storage client for Go
License:        MIT
URL:            https://github.com/storj/uplink
#!RemoteAsset:  sha256:968e4540832f22a2406e359d12a78f2094c17507d3cfc299209a03b63c0bff17
Source0:        https://github.com/storj/uplink/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/apache/arrow/go/v15)
BuildRequires:  go(github.com/calebcase/tmpfile)
BuildRequires:  go(github.com/davecgh/go-spew)
BuildRequires:  go(github.com/flynn/noise)
BuildRequires:  go(github.com/gogo/protobuf)
BuildRequires:  go(github.com/google/pprof)
BuildRequires:  go(github.com/jtolio/noiseconn)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/cpuid/v2)
BuildRequires:  go(github.com/pmezard/go-difflib)
BuildRequires:  go(github.com/spacemonkeygo/monkit/v3)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(github.com/stretchr/testify/assert)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(github.com/zeebo/assert)
BuildRequires:  go(github.com/zeebo/blake3)
BuildRequires:  go(github.com/zeebo/errs)
BuildRequires:  go(github.com/zeebo/mwc)
BuildRequires:  go(github.com/zeebo/sudo)
BuildRequires:  go(golang.org/x/crypto)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(gopkg.in/yaml.v3)
BuildRequires:  go(storj.io/common)
BuildRequires:  go(storj.io/drpc)
BuildRequires:  go(storj.io/eventkit)
BuildRequires:  go(storj.io/infectious)
BuildRequires:  go(storj.io/picobuf)

Provides:       go(%{go_import_path}) = %{version}

%description
Uplink provides Go access to Storj decentralized object storage, including
access grants, buckets, object uploads, and downloads.

%prep -a
# This separately versioned integration module requires a Storj cluster.
rm -rf testsuite

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
