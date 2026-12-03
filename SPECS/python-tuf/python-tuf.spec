# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kimmy <yucheng.or@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname tuf

Name:           python-%{srcname}
Version:        7.0.1
Release:        %autorelease
Summary:        Secure updater framework for Python
License:        Apache-2.0 OR MIT
URL:            https://www.updateframework.com
VCS:            git:https://github.com/theupdateframework/python-tuf.git
#!RemoteAsset:  sha256:5ada1db78da3518fa851e28588f4b2249b8662a28ae528f54afa2a1de541fb31
Source0:        https://files.pythonhosted.org/packages/source/t/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

# Waiting for upstream to release a new version... - 251
Patch2000:      2000-Relax-hatchling-version-limit.patch

BuildOption(install):  -l %{srcname}
BuildOption(check):  %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(hatchling) >= 1.32
BuildRequires:  python3dist(requests)
BuildRequires:  python3dist(securesystemslib) >= 1
BuildRequires:  python3dist(urllib3) < 3
BuildRequires:  python3dist(urllib3) >= 1.21.1

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

Requires:       python3dist(requests)

%description
The Update Framework secures software update systems against repository and
signing-key compromise. This package provides its Python metadata, repository,
and client implementations.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE LICENSE-MIT

%changelog
%autochangelog
