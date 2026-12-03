# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname nab-index
%global pypi_name nab_index

Name:           python-%{srcname}
Version:        0.0.28
Release:        %autorelease
Summary:        PyPI Simple API client and on-disk cache for nab
License:        MIT
URL:            https://github.com/notatallshaw/nab
#!RemoteAsset:  sha256:f9ad8cc4aa13864d15bc802165d6c678d5a0417b9d6124e3a00d417125d876b0
Source0:        https://files.pythonhosted.org/packages/source/n/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Index client used by nab and by pipdeptree's from-index command.
The default pipdeptree command reads the local environment and does not use this client.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
