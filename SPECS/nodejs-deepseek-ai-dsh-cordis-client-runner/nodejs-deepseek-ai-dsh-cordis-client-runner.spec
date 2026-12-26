# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-cordis-client-runner
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Browser half of dynamic dual-half plugin packages: event subscription, closure evaluation, guard facade, and loader entries
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:b9959d7ec3134dccd90037949c503639c1277d2090c48e10c4a75975f75ae1f5
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-cordis-client-runner/-/dsh-cordis-client-runner-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-cordis-client-runner) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Browser half of dynamic dual-half plugin packages: event subscription, closure evaluation, guard facade, and loader entries

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cordis-client-runner/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cordis-client-runner/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cordis-client-runner

%changelog
%autochangelog
