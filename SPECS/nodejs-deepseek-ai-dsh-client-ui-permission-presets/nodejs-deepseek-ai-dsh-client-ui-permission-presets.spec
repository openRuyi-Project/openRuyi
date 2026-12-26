# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-permission-presets
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Permission surfaces: a new-session default in General settings and a current-session /permission popup over the permissions projection
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c5a389b354192bac0ff90714b1e2c901afb44a14572e06a336619a686b8c3c54
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-permission-presets/-/dsh-client-ui-permission-presets-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-permission-presets) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Permission surfaces: a new-session default in General settings and a current-session /permission popup over the permissions projection

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-permission-presets/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-permission-presets/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-permission-presets

%changelog
%autochangelog
