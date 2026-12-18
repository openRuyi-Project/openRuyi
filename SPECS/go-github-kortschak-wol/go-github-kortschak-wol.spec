# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           wol
%define go_import_path  github.com/kortschak/wol
%define commit_id da482cc4850ab8c289f8412f52466e4dc872843d

Name:           go-github-kortschak-wol
Version:        0+git20200729.da482cc
Release:        %autorelease
Summary:        Wake-on-LAN packet support for Go
License:        BSD-3-Clause
URL:            https://github.com/kortschak/wol
#!RemoteAsset:  sha256:c2a2432504dda1b17f18bb7799944eade0da9f58196c98813148fb41a08fdc0a
Source0:        https://github.com/kortschak/wol/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
This package constructs and sends Wake-on-LAN magic packets.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
