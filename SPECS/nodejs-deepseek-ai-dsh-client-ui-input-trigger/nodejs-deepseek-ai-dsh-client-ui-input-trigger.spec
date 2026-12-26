# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-input-trigger
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Input trigger pipeline: '/' and '@' detection, candidate menu, pick routing to registered sources
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:10f43d8959ee8eccc2d1a7a3819cc1ffd7a7ed7601a882a48a1e2392cea61de4
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-input-trigger/-/dsh-client-ui-input-trigger-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-input-trigger) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Input trigger pipeline: '/' and '@' detection, candidate menu, pick routing to registered sources

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-input-trigger/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-input-trigger/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-input-trigger

%changelog
%autochangelog
