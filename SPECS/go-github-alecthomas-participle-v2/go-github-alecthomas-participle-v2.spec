# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Julian Zhu <julian.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           participle
%define go_import_path  github.com/alecthomas/participle/v2
# Conformance tests invoke scripts/participle to build and run a codegen tool.
%define go_test_exclude %{go_import_path}/lexer/internal/conformance

Name:           go-github-alecthomas-participle-v2
Version:        2.1.4
Release:        %autorelease
Summary:        A parser library for Go
License:        MIT
URL:            https://github.com/alecthomas/participle
#!RemoteAsset:  sha256:bb274eb38e9496635b04ed7f5aa3fba072afe35c7f32665aa96b23f1cb3fc1a4
Source0:        https://github.com/alecthomas/participle/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/alecthomas/assert/v2)
BuildRequires:  go(github.com/alecthomas/kong)
BuildRequires:  go(github.com/alecthomas/repr)

Requires:       go(github.com/alecthomas/repr)

%description
A dead simple parser package for Go

%files
%doc README*
%license COPYING
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
