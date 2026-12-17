# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           parentdeath
%define go_import_path  github.com/bradfitz/parentdeath
%define commit_id       764506aeb900a603e5d61e4fea1eeeaf6002f2ca

Name:           go-github-bradfitz-parentdeath
Version:        0+git20261202.764506aeb900
Release:        %autorelease
Summary:        Notify Go processes when their parent exits
License:        BSD-3-Clause
URL:            https://github.com/bradfitz/parentdeath
#!RemoteAsset:  sha256:297c5b40905a7d0784140fe5959a8ecf9bb937fed401f6e8e396996084b58036
Source0:        https://github.com/bradfitz/parentdeath/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(%{go_import_path}) = %{version}

%description
Parentdeath coordinates a parent process with its children and invokes
a callback when a child can no longer contact its parent session.

%files
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
