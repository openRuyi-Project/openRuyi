# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-unsnap-stream
%define go_import_path  github.com/glycerine/go-unsnap-stream
%define commit_id       9f0cb55181dd3a0a4c168d3dbc72d4aca4853126

Name:           go-github-glycerine-go-unsnap-stream
Version:        0+git20261212.9f0cb55
Release:        %autorelease
Summary:        Streaming Snappy framing for Go
License:        MIT
URL:            https://github.com/glycerine/go-unsnap-stream
#!RemoteAsset:  sha256:f94bb117ebfb3cebf7e84bcebf5131668a319476da4da031519a34ac667cada3
Source0:        https://github.com/glycerine/go-unsnap-stream/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# tests: use the canonical GoConvey import path
Patch2000:      2000-use-canonical-goconvey.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/golang/snappy)
BuildRequires:  go(github.com/smartystreets/goconvey)

Requires:       go(github.com/golang/snappy)

Provides:       go(%{go_import_path}) = %{version}

%description
This library reads and writes Snappy framed streams, allowing compressed
data to be processed incrementally through Go readers and writers.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
