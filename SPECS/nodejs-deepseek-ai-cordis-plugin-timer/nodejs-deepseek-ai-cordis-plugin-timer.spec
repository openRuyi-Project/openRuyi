# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-cordis-plugin-timer
Version:        1.3.1
Release:        %autorelease
Summary:        Timer service for cordis
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:3bc9ddcefbe0a4619dd40f8ad25f9a131388b45743cafec72bd076b7c42ad688
Source0:        https://registry.npmjs.org/@deepseek-ai/cordis-plugin-timer/-/cordis-plugin-timer-1.3.1.tgz
Provides:       npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cosmokit) = 1.10.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cosmokit) = 1.10.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Timer service for cordis

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-timer/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-timer/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/cordis-plugin-timer

%changelog
%autochangelog
