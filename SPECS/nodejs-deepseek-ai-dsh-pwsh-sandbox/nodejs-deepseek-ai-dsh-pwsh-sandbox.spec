# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-pwsh-sandbox
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Sandbox-consuming implementation of the DeepSeek Harness PowerShell executor seam (confines every command via ctx.sandbox, reports denial/enforcement result facts)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:4cb1d7fcc055ee1821c167ea2618b239aae755ca758bd9ef72287c68f46b37b4
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-pwsh-sandbox/-/dsh-pwsh-sandbox-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-pwsh-sandbox) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-shell) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-pwsh-local) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-shell) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-pwsh-local) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Sandbox-consuming implementation of the DeepSeek Harness PowerShell executor seam (confines every command via ctx.sandbox, reports denial/enforcement result facts)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-pwsh-sandbox/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-pwsh-sandbox/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-pwsh-sandbox

%changelog
%autochangelog
