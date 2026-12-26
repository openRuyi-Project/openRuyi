# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-web-frontend
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Web application entry: vite build over the @deepseek-ai/dsh-client-web shell library; dist/ served by apps/cli's dsh web
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a434a593fd4ef66d3204f3c90db580a63740f954d2a68319870452b8dfbf49a2
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-web-frontend/-/dsh-web-frontend-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-web-frontend) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-message-quotes) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-message-quotes) = 0.3.0-rc.5

%description
Web application entry: vite build over the @deepseek-ai/dsh-client-web shell library; dist/ served by apps/cli's dsh web

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-web-frontend/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-web-frontend/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-web-frontend

%changelog
%autochangelog
