# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: HNO3Miracle <xiangao.or@isrc.iscas.ac.cn>
# SPDX-FileContributor: Zitao Zhou <zitao.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname anthropic

Name:           python-%{srcname}
Version:        1.7.0
Release:        %autorelease
Summary:        Official Python library for the Anthropic API
License:        MIT
URL:            https://github.com/anthropics/anthropic-sdk-python
#!RemoteAsset:  sha256:0ab1b04668606ba1ae93f6d9e8dcc2e0c4f0debebd4eea4773a3a595f0836db1
Source0:        https://files.pythonhosted.org/packages/source/a/%{srcname}/%{srcname}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    pyproject

BuildOption(install):  -l %{srcname} -L
# anthropic.lib.tools.mcp imports the optional MCP integration, which is not a
# required runtime dependency of the core anthropic package.
BuildOption(check):  -e anthropic.lib.tools.mcp

BuildRequires:  pkgconfig(python3)
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3dist(anyio)
BuildRequires:  python3dist(distro)
BuildRequires:  python3dist(docstring-parser)
BuildRequires:  python3dist(hatch-fancy-pypi-readme)
BuildRequires:  python3dist(hatchling)
BuildRequires:  python3dist(httpx2) >= 2.0.0
BuildRequires:  python3dist(jiter)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(pydantic)
BuildRequires:  python3dist(sniffio)
BuildRequires:  python3dist(typing-extensions)

Provides:       python3-%{srcname} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
anthropic is the official Python SDK for accessing Anthropic APIs, with both
synchronous and asynchronous clients.

%prep -a
# Upstream pins the build backend to hatchling==1.26.3. The distro build uses
# the packaged hatchling, so relax this before dependencies are calculated.
sed -i 's/hatchling==1.26.3/hatchling>=1.26.3/' pyproject.toml

%files -f %{pyproject_files}
%doc README.md CHANGELOG.md
%license LICENSE

%changelog
%autochangelog
