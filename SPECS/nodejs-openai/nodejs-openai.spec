# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-openai
Version:        7.59.0
Release:        %autorelease
Summary:        The official TypeScript library for the OpenAI API
License:        Apache-2.0
URL:            github:openai/openai-node
VCS:            git:github:openai/openai-node.git
#!RemoteAsset:  sha256:f4eb927c70983b44bddf01e501fda4776b15bfb3d817b73c196b1672b3d1c7d0
Source0:        https://registry.npmjs.org/openai/-/openai-7.59.0.tgz
Provides:       npm(openai) = 7.59.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
The official TypeScript library for the OpenAI API

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/openai/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/openai/package.json

%files
%{_prefix}/lib/node_modules/openai

%changelog
%autochangelog
