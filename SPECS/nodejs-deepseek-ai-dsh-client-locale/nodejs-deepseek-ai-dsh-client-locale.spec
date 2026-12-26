# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-locale
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Locale plugin: Host-backed preference, extensible language catalog, browser fallback, and typed built-in dictionaries
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:2c9c66c4ffc07a458da6e73aa9033ce71f105830f7c9d06cbcea8559b9b48039
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-locale/-/dsh-client-locale-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-locale) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Locale plugin: Host-backed preference, extensible language catalog, browser fallback, and typed built-in dictionaries

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-locale/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-locale/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-locale

%changelog
%autochangelog
