# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname mindact
%global commit 5e6483c1a052b4c7c3b45d324c8f23646fb9e274

Name:           python-%{srcname}
Version:        0.1.0
Release:        %autorelease
Summary:        Embodied policy training and evaluation toolkit
License:        Apache-2.0
URL:            https://github.com/candle-org/MindAct
#!RemoteAsset:  sha256:13c3e109fdee6358a458edfeb828f8bb9c7fd8d7c1b22e0084c1ab7e53e6f181
Source0:        https://github.com/candle-org/MindAct/archive/%{commit}/MindAct-%{commit}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

# Allow building and running against NumPy 2.4 provided by openRuyi.
Patch2000:      2000-relax-numpy-upper-bound.patch

BuildOption(prep):  -n MindAct-%{commit}
BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pytest)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
MindAct is a Python toolkit for embodied-policy configuration, deterministic
evaluation records, experiment manifests, and provenance tracking, with
optional integrations for PyTorch, Hugging Face Hub, LeRobot, and LIBERO.

%generate_buildrequires
%pyproject_buildrequires

%check -a
# Run upstream unit and integration tests for the CPU core and CLI.
%pytest

%files -f %{pyproject_files}
%doc README.md
%{_bindir}/mindact

%changelog
%autochangelog
