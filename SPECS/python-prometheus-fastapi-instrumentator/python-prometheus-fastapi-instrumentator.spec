# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: corestudy <xianglun.ruyi@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname prometheus-fastapi-instrumentator
%global pypi_name prometheus_fastapi_instrumentator

Name:           python-%{srcname}
Version:        8.1.1
Release:        %autorelease
Summary:        Instrument your FastAPI with Prometheus metrics
License:        ISC
URL:            https://github.com/trallnag/prometheus-fastapi-instrumentator
#!RemoteAsset:  sha256:33e74181815083d8ce7ec3da85089ed6a3d80155f0b575bc717ddc1074c095da
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{pypi_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{pypi_name} -L

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(starlette)
BuildRequires:  python3dist(prometheus-client)
BuildRequires:  python3dist(poetry-core)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
A configurable and modular Prometheus Instrumentator for your FastAPI.

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
