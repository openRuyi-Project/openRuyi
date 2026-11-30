# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: zhangjinqiang <jinqiang.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname peewee

Name:           python-%{srcname}
Version:        4.5.3
Release:        %autorelease
Summary:        Small and expressive ORM
License:        MIT
URL:            https://github.com/coleifer/peewee
#!RemoteAsset:  sha256:434576afaf806428a01f84af74c42fde59372c4f6a6eba26d9b5372113344a8a
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname} playhouse pwiz
# Optional sqlcipher3 dependency is not packaged in openRuyi.
BuildOption(check):  -e 'playhouse.sqlcipher_ext'

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(apsw)
BuildRequires:  python3dist(cysqlite)
BuildRequires:  python3dist(flask)
BuildRequires:  python3dist(greenlet)
BuildRequires:  python3dist(pydantic)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Peewee is a small and expressive ORM for Python applications.

%generate_buildrequires
export NO_SQLITE=1
%pyproject_buildrequires

%build -p
export NO_SQLITE=1

%files -f %{pyproject_files}
%doc CHANGELOG.md
%doc README.rst
%{_bindir}/pwiz
%{_bindir}/pwmigrate
%{python3_sitelib}/peewee-stubs/

%changelog
%autochangelog
