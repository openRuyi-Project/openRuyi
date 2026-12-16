# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname wcwidth

Name:           python-%{srcname}
Version:        0.9.5
Release:        %autorelease
Summary:        Measures the displayed width of unicode strings in a terminal
License:        MIT
URL:            https://github.com/jquast/wcwidth
#!RemoteAsset:  sha256:713534e2ecb16e0fc39f19e0a5dda997da76d010953e9e8f803e7971f8accd80
Source0:        https://files.pythonhosted.org/packages/source/w/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

BuildOption(install):  %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
This API is mainly for Terminal Emulator implementors, or those writing programs
that expect to interpreted by a terminal emulator and wish to determine the
printable width of a string on a Terminal.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream pytest suite against the installed wheel (including the C extension),
# overriding tox.ini coverage addopts.
%pytest -o addopts="" --import-mode=importlib tests

%files -f %{pyproject_files}
%doc README.rst
%license LICENSE

%changelog
%autochangelog
