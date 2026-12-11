# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           infectious
%define go_import_path  storj.io/infectious

Name:           go-storj-infectious
Version:        1.0.1
Release:        %autorelease
Summary:        Reed-Solomon error correction for Go
License:        MIT AND BSD-2-Clause
URL:            https://github.com/storj/infectious
#!RemoteAsset:  sha256:118e5bcddbfb5abb49158d3b125b90a25aea9a641cce995a10b6975e94dc3d7a
Source0:        https://github.com/storj/infectious/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(%{go_import_path}) = %{version}

%description
Infectious implements Reed-Solomon forward error correction, including
Berlekamp-Welch decoding to reconstruct data and correct corrupted shares.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
