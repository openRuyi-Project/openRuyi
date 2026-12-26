# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-mcp-account
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        MCP connector accounts on the Plugins page: each connector's OAuth server in the connector account registry, authorized through the MCP manager
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:4fd4621c52baf20cba3538becd438deed1c93fed06f72da8d3c0f1d983cc2ed2
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-mcp-account/-/dsh-mcp-account-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-mcp-account) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
MCP connector accounts on the Plugins page: each connector's OAuth server in the connector account registry, authorized through the MCP manager

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-mcp-account/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-mcp-account/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-mcp-account

%changelog
%autochangelog
