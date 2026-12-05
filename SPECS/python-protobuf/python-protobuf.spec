# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname protobuf

Name:           python-%{srcname}
Version:        7.36.2
Release:        %autorelease
Summary:        Python bindings for Protocol Buffers
License:        BSD-3-Clause
URL:            https://developers.google.com/protocol-buffers/
#!RemoteAsset:  sha256:497d0463ff3316681da6c0b9e8d06cb465d61abce00b613ab42226175644d1bb
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  -l google
# ModuleNotFoundError: No module named 'google_benchmark'
BuildOption(check):  -e 'google.protobuf.internal.json_format_benchmark'
BuildOption(check):  -e 'google.protobuf.internal.message_benchmark'

BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(protobuf)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Protocol Buffers are Google's data interchange format.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
