# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-experimental-session-inspector
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental virtualized Session log and live Chat group/node inspectors
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:01bf782372a6514fafcad7c4c9de54e77174e9d1cb527945da7797e96c98ea4c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-experimental-session-inspector/-/dsh-experimental-session-inspector-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-experimental-session-inspector) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Experimental virtualized Session log and live Chat group/node inspectors

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-session-inspector/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-session-inspector/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-experimental-session-inspector

%changelog
%autochangelog
