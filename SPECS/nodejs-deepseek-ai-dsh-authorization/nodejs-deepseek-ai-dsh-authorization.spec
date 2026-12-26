# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-authorization
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Authorization seam (ctx.authorization): plugin-owned flows that obtain a credential through a conversation with the human
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:cc8027cb7f41608c046558c2bc85b12e335409699837971b2c20ac98a41d049a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-authorization/-/dsh-authorization-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-authorization) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-credentials) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5

%description
Authorization seam (ctx.authorization): plugin-owned flows that obtain a credential through a conversation with the human

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-authorization/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-authorization/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-authorization

%changelog
%autochangelog
