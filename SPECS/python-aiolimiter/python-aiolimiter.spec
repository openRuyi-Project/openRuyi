# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname aiolimiter

Name:           python-%{srcname}
Version:        1.3.0
Release:        %autorelease
Summary:        An efficient implementation of a rate limiter for asyncio
License:        MIT
URL:            https://github.com/mjpieters/aiolimiter
#!RemoteAsset:  sha256:7343008c2228e89def7d4ce29ab98ee98822bf5db69018c09c90088929f7c104
Source0:        https://files.pythonhosted.org/packages/source/a/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  aiolimiter

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(hatchling) >= 1.27
BuildRequires:  python3dist(uv-dynamic-versioning) >= 0.8

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
An efficient implementation of a rate limiter for asyncio, compatible with
the asyncio.Semaphore interface.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}

%changelog
%autochangelog
