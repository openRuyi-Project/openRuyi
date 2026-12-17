# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: zhangjinqiang <jinqiang.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname mistune

Name:           python-%{srcname}
Version:        3.4.0
Release:        %autorelease
Summary:        Fast and extensible Markdown parser in Python
License:        BSD-3-Clause
URL:            https://github.com/lepture/mistune
#!RemoteAsset:  sha256:2eaf7952af928ca8d33b779762effc1da517b62c6ad85ec8ca957e3b07b9782a
Source0:        https://files.pythonhosted.org/packages/source/m/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Mistune is a fast and extensible Markdown parser with useful plugins and
renderers.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream pytest test suite
%pytest

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE
%{_bindir}/mistune

%changelog
%autochangelog
