# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-ristretto
%define go_import_path  github.com/bwesterb/go-ristretto

Name:           go-github-bwesterb-go-ristretto
Version:        1.2.4
Release:        %autorelease
Summary:        Pure Go implementation of the Ristretto prime-order group
License:        MIT
URL:            https://github.com/bwesterb/go-ristretto
#!RemoteAsset:  sha256:d8fd053831382b0001ad49411953479e2781459b161c8f9eee2d4bff2dbbd396
Source0:        https://github.com/bwesterb/go-ristretto/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Pure Go implementation of the Ristretto prime-order group built from
Edwards25519.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
