# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-simplejson
%define go_import_path  github.com/bitly/go-simplejson

Name:           go-github-bitly-go-simplejson
Version:        0.5.1
Release:        %autorelease
Summary:        a Go package to interact with arbitrary JSON
License:        MIT
URL:            https://github.com/bitly/go-simplejson
#!RemoteAsset:  sha256:ef4c1cc5aa25a5d681b7cc22c6eac7d60efd705a1ac4da60e5d8fd7ab942db48
Source0:        https://github.com/bitly/go-simplejson/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

%description
a Go package to interact with arbitrary JSON

%files
%license LICENSE*
%doc README*
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
