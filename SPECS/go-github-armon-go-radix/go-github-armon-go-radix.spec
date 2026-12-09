# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-radix
%define go_import_path  github.com/armon/go-radix

Name:           go-github-armon-go-radix
Version:        1.0.0
Release:        %autorelease
Summary:        Golang implementation of Radix trees
License:        MIT
URL:            https://github.com/armon/go-radix
#!RemoteAsset:  sha256:9e5238a553708bccf930d1f9d0ce62ce30d92602b64ea248585ce06ec7bfee17
Source0:        https://github.com/armon/go-radix/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
Provides the radix package that implements a radix tree
(http://en.wikipedia.org/wiki/Radix_tree). The package only provides a
single Tree implementation, optimized for sparse nodes.

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
