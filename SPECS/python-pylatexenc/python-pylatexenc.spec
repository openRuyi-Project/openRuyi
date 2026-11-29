# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname pylatexenc

Name:           python-%{srcname}
Version:        2.11
Release:        %autorelease
Summary:        Simple LaTeX parser providing latex-to-unicode and unicode-to-latex conversion
License:        MIT
URL:            https://github.com/phfaist/pylatexenc
#!RemoteAsset:  sha256:305a072a99ce736246049c9da05841b9d718c0f7ea8888f5f596cf15cb621053
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
Simple LaTeX parser providing latex-to-unicode and unicode-to-latex conversion

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%{_bindir}/latex2text
%{_bindir}/latexencode
%{_bindir}/latexwalker

%changelog
%autochangelog
