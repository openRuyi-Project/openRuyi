# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-resources
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Unified client resource model: protocol-registered providers turn URL addresses into live values, consumed through the useResource global standard hook
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:08c5706f682c0b5c0fa9e6cf70e05ac9618ce4a7b5b6139adf26e6e3acb1d7c0
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-resources/-/dsh-client-resources-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-resources) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Unified client resource model: protocol-registered providers turn URL addresses into live values, consumed through the useResource global standard hook

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-resources/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-resources/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-resources

%changelog
%autochangelog
