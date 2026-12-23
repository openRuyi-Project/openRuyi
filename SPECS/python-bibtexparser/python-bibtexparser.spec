# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname bibtexparser

Name:           python-%{srcname}
Version:        2.1.0
Release:        %autorelease
Summary:        A BibTeX parsing library
License:        MIT
URL:            https://github.com/sciunto-org/python-bibtexparser
#!RemoteAsset:  sha256:9f48851eef4693cb7ef6897f7628966c5d0ef49b6403b13a862679a4c313d176
Source0:        https://files.pythonhosted.org/packages/source/b/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(pylatexenc) >= 2.10

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
BibtexParser is a python library to parse BibTeX files. It provides tools for reading and writing BibTeX files.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
