# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-authentication-token
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Default token authentication provider and HTTP cookie exchange
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:79d25584787f77139219d7ca88a4ba65a089d783f2869742c95f04f29513e3f9
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-authentication-token/-/dsh-host-authentication-token-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-authentication-token) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-device-hub) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-client-connection) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-device-hub) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-client-connection) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5

%description
Default token authentication provider and HTTP cookie exchange

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-authentication-token/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-authentication-token/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-authentication-token

%changelog
%autochangelog
