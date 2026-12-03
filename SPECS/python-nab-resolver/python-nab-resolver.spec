# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname nab-resolver
%global pypi_name nab_resolver

Name:           python-%{srcname}
Version:        0.0.28
Release:        %autorelease
Summary:        Generic PubGrub dependency-resolver core
License:        MIT
URL:            https://github.com/notatallshaw/nab
#!RemoteAsset:  sha256:35434ee8b9661c57fb926009d4efc3606160c076524e607f7c17eb0478040fbe
Source0:        https://files.pythonhosted.org/packages/source/n/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Standard-library PubGrub solver used by nab.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
