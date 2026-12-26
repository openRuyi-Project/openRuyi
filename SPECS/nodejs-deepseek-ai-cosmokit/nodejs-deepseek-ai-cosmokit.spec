# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-cosmokit
Version:        1.10.1
Release:        %autorelease
Summary:        A collection of common utilities
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:1a1805ff092f071020d3da1161b26d73c773e4042c700092dfb69230409b8e20
Source0:        https://registry.npmjs.org/@deepseek-ai/cosmokit/-/cosmokit-1.10.1.tgz
Provides:       npm(@deepseek-ai/cosmokit) = 1.10.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A collection of common utilities

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cosmokit/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cosmokit/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/cosmokit

%changelog
%autochangelog
