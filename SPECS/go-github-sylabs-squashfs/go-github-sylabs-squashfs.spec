# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           squashfs
%define go_import_path  github.com/sylabs/squashfs

Name:           go-github-sylabs-squashfs
Version:        1.0.6
Release:        %autorelease
Summary:        Go library for github.com/sylabs/squashfs
License:        MIT
URL:            https://github.com/sylabs/squashfs
#!RemoteAsset:  sha256:00d8758aabe868f5e245718be0def41098f47930b894ed4b24d8982d8da98a64
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# TestMisc, TestExtractQuick, TestSingleFile, and TestReader fetch https://darkstorm.tech/files/LinuxPATest.sfs in offline %check.
BuildOption(check):  -skip '^TestMisc$|^TestExtractQuick$|^TestSingleFile$|^TestReader$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  squashfs-tools
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/pierrec/lz4/v4)
BuildRequires:  go(github.com/therootcompany/xz)
BuildRequires:  go(github.com/ulikunitz/xz)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/pierrec/lz4/v4)
Requires:       go(github.com/therootcompany/xz)
Requires:       go(github.com/ulikunitz/xz)

%description
This package provides the Go library source for github.com/sylabs/squashfs.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
