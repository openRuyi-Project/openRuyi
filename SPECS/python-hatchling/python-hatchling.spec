# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname hatchling

Name:           python-%{srcname}
# Before upgrading, check whether python-securesystemslib still requires this Hatchling version.
Version:        1.32.4
Release:        %autorelease
Summary:        The build backend used by Hatch
License:        MIT
URL:            https://pypi.org/project/hatchling
# TODO: Use %%{pypi_source %%{srcname} %%{version}} in the future - 251
#       Otherwise https://files.pythonhosted.org/packages/source/a/abc/%%{srcname}-%%{version}.tar.gz
#!RemoteAsset:  sha256:c4468f73144c054d2aab4ef0f0378c43b9878bf07f8ffd6b79690e970d375f07
Source0:        https://files.pythonhosted.org/packages/source/h/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l hatchling

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(packaging)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pathspec)
BuildRequires:  python3dist(pluggy)
BuildRequires:  python3dist(trove-classifiers)
BuildRequires:  python3dist(tomlkit)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This is the extensible, standards compliant build backend used by Hatch.

%files -f %{pyproject_files}
%doc README.md
%{_bindir}/hatchling

%changelog
%autochangelog
