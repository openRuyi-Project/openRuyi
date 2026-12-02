# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname argparse-manpage

Name:           python-%{srcname}
Version:        4.8
Release:        %autorelease
Summary:        Build manual page from Python's ArgumentParser object
License:        Apache-2.0
URL:            https://github.com/praiskup/argparse-manpage
#!RemoteAsset:  sha256:d55ce1c246479ddd82871170a8cc543a6831bb68c87a298e47f0663a9330b74f
Source0:        https://files.pythonhosted.org/packages/source/a/%{srcname}/argparse_manpage-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l argparse_manpage build_manpages +auto

BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(pytest)
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This package provides tools to build manual pages from Python's
ArgumentParser object.

%pyproject_extras_subpkg -n python-%{srcname} setuptools

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README*

%changelog
%autochangelog
