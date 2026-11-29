# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Xuhai Chang <xuhai.oerv@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname cohere

Name:           python-%{srcname}
Version:        7.1.1
Release:        %autorelease
Summary:        Python Library for Accessing the Cohere API
License:        MIT
URL:            https://github.com/cohere-ai/cohere-python
#!RemoteAsset:  sha256:3b0fe2e4ab255db4939783c085d935d1f694f09fd625d60ce14c94fd92792889
Source0:        https://files.pythonhosted.org/packages/source/c/%{srcname}/cohere-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  %{srcname}

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(fastavro)
BuildRequires:  python3dist(httpx)
BuildRequires:  python3dist(pydantic)
BuildRequires:  python3dist(pydantic-core)
BuildRequires:  python3dist(requests)
BuildRequires:  python3dist(tokenizers)
BuildRequires:  python3dist(types-requests)
BuildRequires:  python3dist(typing-extensions)
BuildRequires:  python3dist(poetry-core)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
The Cohere Python SDK allows access to Cohere models across many different
platforms: the cohere platform, AWS (Bedrock, Sagemaker), Azure, GCP and
Oracle OCI.

%generate_buildrequires
%pyproject_buildrequires

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
%autochangelog
