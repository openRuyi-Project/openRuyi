# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-cordis-plugin-loader
Version:        1.2.1
Release:        %autorelease
Summary:        Plugin loader for cordis
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f38c8d6771b9c4d2eaa36274139599a3447e10161367f8f0b786ca2b89b71253
Source0:        https://registry.npmjs.org/@deepseek-ai/cordis-plugin-loader/-/cordis-plugin-loader-1.2.1.tgz
Provides:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cosmokit) = 1.10.1
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cosmokit) = 1.10.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Plugin loader for cordis

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-loader/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-loader/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-loader

%changelog
%autochangelog
