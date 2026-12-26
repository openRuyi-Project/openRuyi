# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-http-proxy
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Process-wide outbound HTTP proxy policy for DeepSeek Harness: resolve it from the launch environment and install it as undici's global dispatcher
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:625ff56c62b7d271531cbd59e5aabbccc03148b8f0d226d0fa60c0f5a17855fb
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-http-proxy/-/dsh-http-proxy-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-http-proxy) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(undici) = 8.12.4
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(undici) = 8.12.4
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Process-wide outbound HTTP proxy policy for DeepSeek Harness: resolve it from the launch environment and install it as undici's global dispatcher

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-http-proxy/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-http-proxy/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-http-proxy

%changelog
%autochangelog
