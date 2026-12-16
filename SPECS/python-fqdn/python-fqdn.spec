# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: zhangjinqiang <jinqiang.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname fqdn

Name:           python-%{srcname}
Version:        1.6.0
Release:        %autorelease
Summary:        Fully qualified domain name validation
License:        MPL-2.0
URL:            https://github.com/ypcrts/fqdn
#!RemoteAsset:  sha256:e39bf62e2a9481aa2cb780554fdfd944dd8ee5f230eb831684d539cbafed8de2
Source0:        https://files.pythonhosted.org/packages/source/f/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
fqdn validates fully qualified domain names according to RFC 1123.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream RFC 1123 FQDN validation unit tests.
%pytest

%files -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
