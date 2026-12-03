# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname nab

Name:           python-%{srcname}
Version:        0.0.28
Release:        %autorelease
Summary:        PubGrub-based dependency resolver for Python packages
License:        MIT
URL:            https://github.com/notatallshaw/nab
#!RemoteAsset:  sha256:cf9a22b33d3900141659015d5e87037333769660c51323ce21510d007cef4a78
Source0:        https://files.pythonhosted.org/packages/source/n/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
# Watch out for python3dist(hatchling)
# When we upgrading these - 251
BuildRequires:  python3dist(nab-index)
BuildRequires:  python3dist(nab-markersets)
BuildRequires:  python3dist(nab-project)
BuildRequires:  python3dist(nab-provider)
BuildRequires:  python3dist(nab-resolver)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Dependency locker and downloader for Python packages.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/nab

%changelog
%autochangelog
