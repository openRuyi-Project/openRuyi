# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname python-ulid
%global pypi_name python_ulid

Name:           python-%{srcname}
Version:        4.0.1
Release:        %autorelease
Summary:        Universally unique lexicographically sortable identifier
License:        MIT
URL:            https://github.com/mdomke/python-ulid
#!RemoteAsset:  sha256:bbeec02556190bb9dc3401faa7268696acbfbe7b6db9908c155dc3548629f20c
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l ulid

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(typing-extensions)

Requires:       python3dist(typing-extensions)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
A ULID is a universally unique lexicographically sortable identifier.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE
%{_bindir}/ulid

%changelog
%autochangelog
