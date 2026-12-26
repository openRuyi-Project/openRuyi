# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-context-menu
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Typed, plugin-extensible context menus with captured targets and shared Web presentation
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:8afa776bb1589de30d835d1b77a546341f3cc40b4b0f69c31657803e06454d23
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-context-menu/-/dsh-client-ui-context-menu-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-context-menu) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Typed, plugin-extensible context menus with captured targets and shared Web presentation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-context-menu/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-context-menu/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-context-menu

%changelog
%autochangelog
