# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname zipremove

Name:           python-%{srcname}
Version:        0.10.0
Release:        %autorelease
Summary:        Provide an extended zipfile.ZipFile with remove-related capabilities
License:        MIT
URL:            https://github.com/danny0838/zipremove
#!RemoteAsset:  sha256:3c5957c115447b54299d3a23128764b59c4558fc98c4b878ff2dbc5db8a62021
Source0:        https://files.pythonhosted.org/packages/source/z/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This package extends the native zipfile module with remove-related capabilities.
The same codebase is currently being integrated into the CPython standard library
and is scheduled to be available natively in Python 3.16.

This package serves as a backport to support these future features today.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE.txt

%changelog
%autochangelog
