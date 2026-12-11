# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tracetagger
%define go_import_path  github.com/jtolds/tracetagger/v2

Name:           go-github-jtolds-tracetagger-v2
Version:        2.0.0~rc5
Release:        %autorelease
Summary:        Tracing tags for Go
License:        Apache-2.0
URL:            https://github.com/jtolds/tracetagger
#!RemoteAsset:  sha256:64fe472585b4acd937cd3aaa5945741e3f7825b75838e51ea39ef550dd2cccbe
Source0:        https://github.com/jtolds/tracetagger/archive/v2.0.0-rc5.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/spacemonkeygo/monkit/v3)

Provides:       go(%{go_import_path}) = %{version}

%description
Tracetagger associates metadata with execution traces for application
instrumentation and diagnostic tooling.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
