# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-environment
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Static host facts (OS version/build, architecture, CPU, memory) shared by telemetry reporting channels
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ab7b15902493d83123805cbad481290da6738c869aaa85e51f998c28023c3ea0
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-environment/-/dsh-host-environment-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-environment) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Static host facts (OS version/build, architecture, CPU, memory) shared by telemetry reporting channels

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-environment/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-environment/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-environment

%changelog
%autochangelog
