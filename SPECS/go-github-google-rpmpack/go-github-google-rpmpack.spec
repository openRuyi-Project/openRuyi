# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           rpmpack
%define go_import_path  github.com/google/rpmpack

Name:           go-github-google-rpmpack
Version:        0.7.1
Release:        %autorelease
Summary:        Pure-Go library for creating RPM archives
License:        Apache-2.0
URL:            https://github.com/google/rpmpack
#!RemoteAsset:  sha256:86c6197d30e13445ff5df2ce8af700dc178e0ed6d528ba7a40298a0988addc22
Source0:        https://github.com/google/rpmpack/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/cavaliergopher/cpio)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/klauspost/pgzip)
BuildRequires:  go(github.com/ulikunitz/xz)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/cavaliergopher/cpio)
Requires:       go(github.com/klauspost/compress)
Requires:       go(github.com/klauspost/pgzip)
Requires:       go(github.com/ulikunitz/xz)

%description
rpmpack is a pure-Go library for constructing and signing RPM v3/v4 binary
packages without shelling out to external rpmbuild tools.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
