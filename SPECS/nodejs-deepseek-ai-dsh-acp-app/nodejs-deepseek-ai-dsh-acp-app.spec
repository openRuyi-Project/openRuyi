# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-acp-app
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        The dsh ACP profile bundle: automation-only JSON-RPC stdio and process lifecycle over dsh-base
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9c4ceadd0a554821c2c7e8b12084ef2dc95290d470af6df46bab046cf90064cd
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-acp-app/-/dsh-acp-app-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-acp-app) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-acp) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
BuildRequires:  npm(commander) = 15.1.0
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-acp) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
Requires:       npm(commander) = 15.1.0
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
The dsh ACP profile bundle: automation-only JSON-RPC stdio and process lifecycle over dsh-base

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-acp-app/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-acp-app/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-acp-app

%changelog
%autochangelog
