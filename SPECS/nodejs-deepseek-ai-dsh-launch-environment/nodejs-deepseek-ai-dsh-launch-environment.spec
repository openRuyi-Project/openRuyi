# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-launch-environment
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Immutable DeepSeek Harness launch environment that records which layer supplied each value
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:0fa759c0284991c0b8d4ad69a8866c530bc6cfa2d973a4406c907c3d6a16a1d4
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-launch-environment/-/dsh-launch-environment-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Immutable DeepSeek Harness launch environment that records which layer supplied each value

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-launch-environment/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-launch-environment/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-launch-environment

%changelog
%autochangelog
