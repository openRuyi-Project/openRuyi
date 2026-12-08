# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname alembic

Name:           python-%{srcname}
Version:        1.20.0
Release:        %autorelease
Summary:        A database migration tool for SQLAlchemy
License:        MIT
URL:            https://alembic.sqlalchemy.org
VCS:            git:https://github.com/sqlalchemy/alembic.git
#!RemoteAsset:  sha256:db505480647bc60386c5369402f4a57a506b7539c9e9ef5e270d45cbbe4939bf
Source:         https://files.pythonhosted.org/packages/source/a/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}
BuildOption(check):  -e "%{srcname}.templates.*" -e "%{srcname}.testing.suite*"

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(setuptools) >= 77.0.3

Requires:       python3dist(sqlalchemy) >= 2
Requires:       python3dist(mako)
Requires:       python3dist(typing-extensions) >= 4.12

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Alembic is a database migration tool written by the author of SQLAlchemy.
It provides a full suite of well-known database migration patterns including
emission of ALTER statements, automatic generation of migration scripts,
and support for multiple databases.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE
%{_bindir}/alembic

%changelog
%autochangelog
