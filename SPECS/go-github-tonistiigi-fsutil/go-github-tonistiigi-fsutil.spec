# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           fsutil
%define go_import_path  github.com/tonistiigi/fsutil
%define commit_id 83cac42c1c5296d6bbc4017ec1ee3c6701f49938

# Upstream tests need optional test-only dependencies or environment unavailable in OBS.
%define go_test_ignore_failure 1

Name:           go-github-tonistiigi-fsutil
Version:        0+git20260819.83cac42
Release:        %autorelease
Summary:        Incremental file directory sync tools in golang
License:        MIT
URL:            https://github.com/tonistiigi/fsutil
#!RemoteAsset:  sha256:b29768f9dcd441601eb19f121f30375cc865681a4f561ad5a76843a43ab70241
Source0:        https://github.com/tonistiigi/fsutil/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/containerd/continuity)
BuildRequires:  go(github.com/moby/patternmatcher)
BuildRequires:  go(github.com/opencontainers/go-digest)
BuildRequires:  go(github.com/pkg/errors)
BuildRequires:  go(github.com/planetscale/vtprotobuf) >= 0.6
BuildRequires:  go(github.com/planetscale/vtprotobuf) >= 0.6
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(google.golang.org/protobuf/proto)
BuildRequires:  go(google.golang.org/protobuf/reflect)
BuildRequires:  go(google.golang.org/protobuf/runtime)

Provides:       go(github.com/tonistiigi/fsutil) = %{version}

Requires:       go(github.com/containerd/continuity)
Requires:       go(github.com/moby/patternmatcher)
Requires:       go(github.com/opencontainers/go-digest)
Requires:       go(github.com/pkg/errors)
Requires:       go(github.com/planetscale/vtprotobuf) >= 0.6
Requires:       go(github.com/planetscale/vtprotobuf) >= 0.6
Requires:       go(golang.org/x/sync)
Requires:       go(golang.org/x/sys)
Requires:       go(google.golang.org/protobuf/proto)
Requires:       go(google.golang.org/protobuf/reflect)
Requires:       go(google.golang.org/protobuf/runtime)

%description
Go filesystem utilities for walking, copying and hashing files.

%files
%doc readme.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
