# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname inscriptis

Name:           python-%{srcname}
Version:        2.7.7
Release:        %autorelease
Summary:        Convert HTML to text
License:        Apache-2.0
URL:            https://github.com/weblyzard/inscriptis
#!RemoteAsset:  sha256:d98d6a2e06dbc21f087a6938efa59fb5746483c0e4ee2174a93936633c5fab2d
Source0:        https://files.pythonhosted.org/packages/source/i/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(fastapi)
BuildRequires:  python3dist(httpx)
BuildRequires:  python3dist(pytest)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Inscriptis converts HTML documents to plain text.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream pytest suite without coverage flags from pyproject.toml addopts
%pytest -o addopts=""

%files -f %{pyproject_files}
%doc README.rst
%{_bindir}/inscript
%{_bindir}/inscriptis-api

%changelog
%autochangelog
